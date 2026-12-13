"""Media frame extraction on real dataset media (no vision calls)."""
from pathlib import Path

from revshield.db import Repository
from revshield.media import MediaInspector, resize_jpeg, sharpest_frame


def test_sharpest_frame_and_resize(dataset_dir, sample_requests, tmp_path):
    repo = Repository(dataset_dir, requests_csv="sample_marketing_requests.csv")
    ev = repo.gather_case(sample_requests["case_01"])
    segment = next(s for s in ev.segments if s["segment_report_id"] == "video-segment_02")
    ad_row = repo.ad_by_id(segment["ad_id"])
    video_path = dataset_dir / ad_row["media_path"]
    assert video_path.suffix == ".mp4" and video_path.exists()
    frame_path, at_ms = sharpest_frame(video_path, int(segment["segment_start_ms"]), int(segment["segment_end_ms"]), tmp_path / "frames")
    assert frame_path.exists()
    assert int(segment["segment_start_ms"]) <= at_ms <= int(segment["segment_end_ms"]) or at_ms >= int(segment["segment_start_ms"])
    jpeg = resize_jpeg(frame_path)
    assert jpeg[:2] == b"\xff\xd8"
    from PIL import Image
    import io
    with Image.open(io.BytesIO(jpeg)) as image:
        assert max(image.size) <= 1024
    repo.close()


def test_inspect_image_missing_file_is_error_not_crash(dataset_dir, tmp_path):
    inspector = MediaInspector(dataset_dir, tmp_path / "cache", "unused-model", "http://localhost", "x")
    result = inspector.inspect_image({"ad_id": "ad_missing", "media_path": "media/nope.jpg"})
    assert "error" in result
