"""Read-only data access. Every evidence read applies the case `as_of` cutoff;
future-dated reports surface only as pending metadata (ids/dates, never values)."""
from __future__ import annotations

import csv
import sqlite3
import threading
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path


def _dec(value) -> Decimal | None:
    if value is None or value == "":
        return None
    return Decimal(str(value))


@dataclass
class CaseEvidence:
    request: dict
    scopes: list[dict] = field(default_factory=list)
    deliveries: list[dict] = field(default_factory=list)
    outcomes_visible: list[dict] = field(default_factory=list)
    outcomes_pending: list[dict] = field(default_factory=list)
    secondary_visible: list[dict] = field(default_factory=list)
    secondary_pending: list[dict] = field(default_factory=list)
    ad_caps: dict[tuple[str, str], Decimal] = field(default_factory=dict)
    ads: dict[str, dict] = field(default_factory=dict)
    segments: list[dict] = field(default_factory=list)
    ab_tests: list[dict] = field(default_factory=list)
    evidence_ids: set[str] = field(default_factory=set)
    brief_text: str = ""


class Repository:
    def __init__(self, dataset_dir: Path, requests_csv: str = "marketing_requests.csv"):
        self.dir = Path(dataset_dir)
        self.requests_csv = requests_csv
        self._local = threading.local()
        self._all_conns: list[sqlite3.Connection] = []
        self._conns_lock = threading.Lock()
        self._requests: dict[str, dict] | None = None
        self._evidence_ids: set[str] | None = None
        self._briefs: dict[str, str] | None = None

    def close(self) -> None:
        with self._conns_lock:
            for conn in self._all_conns:
                try:
                    conn.close()
                except Exception:
                    pass
            self._all_conns.clear()

    def _con(self, name: str) -> sqlite3.Connection:
        # One connection per (thread, database): agent tool threads must never share cursors.
        cache = getattr(self._local, "conns", None)
        if cache is None:
            cache = {}
            self._local.conns = cache
        if name not in cache:
            path = self.dir / name
            conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True, check_same_thread=False)
            conn.row_factory = sqlite3.Row
            cache[name] = conn
            with self._conns_lock:
                self._all_conns.append(conn)
        return cache[name]

    def _rows(self, db_name: str, sql: str, params: tuple = ()) -> list[dict]:
        cur = self._con(db_name).execute(sql, params)
        return [dict(r) for r in cur.fetchall()]

    # -- requests and briefs -------------------------------------------------
    def requests(self) -> dict[str, dict]:
        if self._requests is None:
            with open(self.dir / self.requests_csv, encoding="utf-8", newline="") as fh:
                self._requests = {row["case_id"]: row for row in csv.DictReader(fh)}
        return self._requests

    def request(self, case_id: str) -> dict:
        return self.requests()[case_id]

    def ad_by_id(self, ad_id: str) -> dict | None:
        rows = self._rows("ads.sqlite", "SELECT * FROM ads WHERE ad_id = ?", (ad_id,))
        return rows[0] if rows else None

    def deliveries_by_ad(self, ad_id: str) -> list[dict]:
        return self._rows(
            "delivery_report.sqlite",
            "SELECT * FROM delivery_report WHERE ad_id = ? ORDER BY delivery_id",
            (ad_id,),
        )

    def brief_text(self, campaign_id: str) -> str:
        if self._briefs is None:
            self._briefs = {}
            brief_dir = self.dir / "campaign_briefs"
            if brief_dir.is_dir():
                for path in brief_dir.glob("*.md"):
                    text = path.read_text(encoding="utf-8", errors="replace")
                    for line in text.splitlines():
                        if "Campaign ID" in line and "`" in line:
                            cid = line.split("`")[1].strip()
                            self._briefs[cid] = text
                            break
        return self._briefs.get(campaign_id, "")

    # -- per-case evidence ----------------------------------------------------
    def gather_case(self, request: dict) -> CaseEvidence:
        case_id = request["case_id"]
        as_of = request["as_of"]
        ev = CaseEvidence(request=request)
        ev.brief_text = self.brief_text(request.get("campaign_id", ""))
        ev.evidence_ids = set(self.all_evidence_ids()) | {case_id}

        ev.scopes = self._rows(
            "case_scopes.sqlite",
            "SELECT * FROM case_scopes WHERE case_id = ? ORDER BY scope_id",
            (case_id,),
        )
        scope_ids = [s["scope_id"] for s in ev.scopes]
        if not scope_ids:
            return ev
        placeholders = ",".join("?" * len(scope_ids))
        ev.deliveries = self._rows(
            "delivery_report.sqlite",
            f"SELECT * FROM delivery_report WHERE scope_id IN ({placeholders}) AND delivery_date <= ? ORDER BY delivery_id",
            (*scope_ids, as_of),
        )
        delivery_ids = [d["delivery_id"] for d in ev.deliveries]
        if not delivery_ids:
            return ev
        dph = ",".join("?" * len(delivery_ids))
        del_to_ad = {d["delivery_id"]: d["ad_id"] for d in ev.deliveries}

        outcome_rows = self._rows(
            "outcome_reports.sqlite",
            f"SELECT * FROM outcome_reports WHERE delivery_id IN ({dph}) ORDER BY reported_on, report_id",
            tuple(delivery_ids),
        )
        for row in outcome_rows:
            if row["reported_on"] <= as_of:
                ev.outcomes_visible.append(row)
            else:
                ev.outcomes_pending.append({
                    "report_id": row["report_id"], "delivery_id": row["delivery_id"],
                    "event": row["event"], "reported_on": row["reported_on"],
                    "settles_on": row["settles_on"],
                })

        secondary_rows = self._rows(
            "secondary_reports.sqlite",
            f"SELECT * FROM secondary_reports WHERE delivery_id IN ({dph}) ORDER BY reported_on, report_id",
            tuple(delivery_ids),
        )
        for row in secondary_rows:
            if row["reported_on"] <= as_of:
                ev.secondary_visible.append(row)
            else:
                ev.secondary_pending.append({
                    "report_id": row["report_id"], "delivery_id": row["delivery_id"],
                    "metric": row["metric"], "reported_on": row["reported_on"],
                    "settles_on": row["settles_on"], "window_days": row["window_days"],
                })

        # Applicable ad cap per (scope, ad): latest reported_on <= as_of with effective_on <= as_of.
        limit_rows = self._rows(
            "ad_limits.sqlite",
            f"SELECT * FROM ad_limits WHERE scope_id IN ({placeholders}) ORDER BY reported_on DESC, effective_on DESC, limit_id DESC",
            tuple(scope_ids),
        )
        for row in limit_rows:
            key = (row["scope_id"], row["ad_id"])
            if key in ev.ad_caps:
                continue
            if row["effective_on"] <= as_of and row["reported_on"] <= as_of:
                cap = _dec(row["max_spend_usd"])
                if cap is not None:
                    ev.ad_caps[key] = cap

        ad_ids = sorted({d["ad_id"] for d in ev.deliveries})
        if ad_ids:
            aph = ",".join("?" * len(ad_ids))
            for row in self._rows("ads.sqlite", f"SELECT * FROM ads WHERE ad_id IN ({aph})", tuple(ad_ids)):
                ev.ads[row["ad_id"]] = row

        for row in self._rows(
            "video_segment_metrics.sqlite",
            f"SELECT * FROM video_segment_metrics WHERE delivery_id IN ({dph}) ORDER BY segment_start_ms",
            tuple(delivery_ids),
        ):
            row = dict(row)
            row["ad_id"] = del_to_ad.get(row["delivery_id"])
            ev.segments.append(row)

        ev.ab_tests = self._rows(
            "ab_tests.sqlite",
            f"SELECT * FROM ab_tests WHERE delivery_id IN ({dph}) AND reported_on <= ? ORDER BY comparison_id, arm_id",
            (*delivery_ids, as_of),
        )
        return ev

    def all_evidence_ids(self) -> set[str]:
        if self._evidence_ids is None:
            ids: set[str] = set(self.requests().keys())
            queries = [
                ("case_scopes.sqlite", "SELECT scope_id FROM case_scopes"),
                ("ads.sqlite", "SELECT ad_id, campaign_id FROM ads"),
                ("delivery_report.sqlite", "SELECT delivery_id FROM delivery_report"),
                ("outcome_reports.sqlite", "SELECT report_id FROM outcome_reports"),
                ("secondary_reports.sqlite", "SELECT report_id FROM secondary_reports"),
                ("ad_limits.sqlite", "SELECT limit_id FROM ad_limits"),
                ("ab_tests.sqlite", "SELECT DISTINCT comparison_id, arm_id FROM ab_tests"),
                ("video_segment_metrics.sqlite", "SELECT segment_report_id FROM video_segment_metrics"),
            ]
            for db_name, sql in queries:
                for row in self._con(db_name).execute(sql):
                    for value in row:
                        if value:
                            ids.add(str(value))
            self._evidence_ids = ids
        return self._evidence_ids
