"""Media inspection: ffmpeg frame extraction at exact segment timestamps,
OpenCV sharpest-frame selection, Pillow resize/JPEG, vision model description.
Results cached by content hash so reruns never re-spend vision tokens."""
from __future__ import annotations

import base64
import hashlib
import json
import shutil
import subprocess
import threading
from pathlib import Path

PROMPT_VERSION = "v1"
IMAGE_PROMPT = (
    "Describe this ad image in detail relevant to creative decisions: main subject, person, "
    "object and background; any visible text verbatim; product visibility; call-to-action cues. "
    "Be concise and factual."
)
SEGMENT_PROMPT = (
    "Describe this video frame in detail relevant to creative decisions: scene, people, objects, "
    "product visibility, and any visible text verbatim. Be concise and factual."
)


def _ffmpeg_exe() -> str:
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        exe = shutil.which("ffmpeg")
        if not exe:
            raise RuntimeError("ffmpeg not found (install imageio-ffmpeg or put ffmpeg on PATH)")
        return exe


def extract_frame(video_path: Path, at_ms: int, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    seconds = at_ms / 1000.0
    result = subprocess.run(
        [_ffmpeg_exe(), "-y", "-ss", f"{seconds:.3f}", "-i", str(video_path),
         "-frames:v", "1", "-update", "1", "-q:v", "3", str(out_path)],
        capture_output=True, text=True, timeout=120,
    )
    if result.returncode != 0 or not out_path.exists():
        raise RuntimeError(f"ffmpeg frame extract failed at {at_ms}ms: {result.stderr[-400:]}")
    return out_path


def sharpest_frame(video_path: Path, start_ms: int, end_ms: int, work_dir: Path) -> tuple[Path, int]:
    """Extract candidate frames near the segment midpoint; OpenCV Laplacian variance picks the sharpest."""
    import cv2

    work_dir.mkdir(parents=True, exist_ok=True)
    mid = (start_ms + end_ms) // 2
    candidates = sorted({max(start_ms, mid - 500), mid, min(end_ms, mid + 500), start_ms})
    best_path: Path | None = None
    best_ms = mid
    best_score = -1.0
    for i, at_ms in enumerate(candidates):
        frame_path = extract_frame(video_path, at_ms, work_dir / f"frame_{i}.jpg")
        image = cv2.imread(str(frame_path), cv2.IMREAD_GRAYSCALE)
        if image is None:
            continue
        score = float(cv2.Laplacian(image, cv2.CV_64F).var())
        if score > best_score:
            best_score, best_path, best_ms = score, frame_path, at_ms
    if best_path is None:
        raise RuntimeError("no frame could be extracted from segment")
    return best_path, best_ms


def resize_jpeg(image_path: Path, max_edge: int = 1024, quality: int = 85) -> bytes:
    from PIL import Image
    import io

    with Image.open(image_path) as image:
        image = image.convert("RGB")
        image.thumbnail((max_edge, max_edge))
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=quality)
        return buffer.getvalue()


def _window_label(start_ms: int, end_ms: int) -> str:
    s, e = int(start_ms) // 1000, int(end_ms) // 1000
    return f"{s // 60:02d}:{s % 60:02d}–{e // 60:02d}:{e % 60:02d}"


class MediaInspector:
    def __init__(self, dataset_dir: Path, cache_dir: Path, vision_model: str, base_url: str, api_key: str | None,
                 vision_chain: list[str] | None = None):
        self.dataset_dir = Path(dataset_dir)
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.vision_model = vision_model
        self.vision_chain = vision_chain or [vision_model]
        self.base_url = base_url
        self.api_key = api_key
        self.usage_log: list[dict] = []
        self._cache_lock = threading.Lock()

    def _cache_key(self, file_bytes: bytes, extra: str) -> str:
        # Cache only successful primary-model results; keyed by primary vision model.
        digest = hashlib.sha256(file_bytes + extra.encode() + self.vision_model.encode() + PROMPT_VERSION.encode())
        return digest.hexdigest()[:24]

    def _cache_get(self, key: str) -> dict | None:
        path = self.cache_dir / f"{key}.json"
        with self._cache_lock:
            if path.exists():
                return json.loads(path.read_text(encoding="utf-8"))
        return None

    def _cache_put(self, key: str, payload: dict) -> None:
        with self._cache_lock:
            (self.cache_dir / f"{key}.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    def _vision_describe(self, jpeg_bytes: bytes, prompt: str) -> str:
        from openai import OpenAI

        client = OpenAI(base_url=self.base_url, api_key=self.api_key, timeout=180.0, max_retries=0)
        encoded = base64.b64encode(jpeg_bytes).decode()
        markers = ("429", "500", "502", "503", "504", "Timeout", "timed out", "DEGRADED", "Too Many Requests", "Overloaded")
        last_exc: Exception | None = None
        for model_name in self.vision_chain:
            try:
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[{"role": "user", "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded}"}},
                    ]}],
                    max_tokens=800,
                    temperature=0,
                )
            except Exception as exc:
                message = f"{type(exc).__name__}: {str(exc)[:300]}"
                self.usage_log.append({"model": model_name, "input_tokens": 0, "output_tokens": 0, "error": message})
                last_exc = exc
                if any(s in message for s in markers):
                    continue
                raise
            usage = getattr(response, "usage", None)
            record = {"model": model_name, "input_tokens": 0, "output_tokens": 0}
            if usage is not None:
                record["input_tokens"] = int(getattr(usage, "prompt_tokens", 0) or 0)
                record["output_tokens"] = int(getattr(usage, "completion_tokens", 0) or 0)
            self.usage_log.append(record)
            content = response.choices[0].message.content or ""
            if not content.strip():
                # Empty/malformed vision response steps down the chain.
                last_exc = RuntimeError("vision model returned empty content")
                continue
            return content.strip()
        raise RuntimeError(f"all vision models failed in chain {self.vision_chain}: {last_exc}")

    def _media_path(self, ad_row: dict) -> Path:
        rel = ad_row.get("media_path") or ""
        return self.dataset_dir / rel

    def inspect_image(self, ad_row: dict) -> dict:
        ad_id = ad_row["ad_id"]
        path = self._media_path(ad_row)
        base = {"ad_variant_id": ad_id, "media_path": ad_row.get("media_path", "")}
        if not path.exists():
            return {**base, "error": f"media file not found: {path}"}
        if path.suffix.lower() == ".mp4":
            return {**base, "error": "ad media is video; use inspect_video_segment"}
        key = self._cache_key(path.read_bytes(), "image")
        cached = self._cache_get(key)
        if cached is not None:
            return cached
        jpeg = resize_jpeg(path)
        detail = self._vision_describe(jpeg, IMAGE_PROMPT)
        result = {**base, "image_detail": detail, "cached": False}
        self._cache_put(key, result)
        return result

    def inspect_video_segment(self, ad_row: dict, segment: dict) -> dict:
        ad_id = ad_row["ad_id"]
        path = self._media_path(ad_row)
        start_ms, end_ms = int(segment["segment_start_ms"]), int(segment["segment_end_ms"])
        base = {
            "ad_variant_id": ad_id,
            "segment_report_id": segment.get("segment_report_id", ""),
            "media_path": ad_row.get("media_path", ""),
            "window": _window_label(start_ms, end_ms),
            "segment_start_ms": start_ms,
            "segment_end_ms": end_ms,
        }
        if not path.exists():
            return {**base, "error": f"media file not found: {path}"}
        key = self._cache_key(path.read_bytes(), f"seg:{start_ms}:{end_ms}")
        cached = self._cache_get(key)
        if cached is not None:
            return cached
        work_dir = self.cache_dir / key
        frame_path, at_ms = sharpest_frame(path, start_ms, end_ms, work_dir)
        jpeg = resize_jpeg(frame_path)
        detail = self._vision_describe(jpeg, SEGMENT_PROMPT)
        result = {**base, "frame_timestamp_ms": at_ms, "image_detail": detail, "cached": False}
        self._cache_put(key, result)
        return result
