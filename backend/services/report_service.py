import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List

from backend.schemas.campaign import CampaignSummary
from backend.schemas.finding import Finding

REPORTS_DIR = Path(__file__).resolve().parent.parent.parent / "reports"
HISTORY_DIR = REPORTS_DIR / "history"
LATEST_PATH = REPORTS_DIR / "latest_report.json"


def save_report(summary: CampaignSummary, findings: List[Finding]) -> Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)

    payload = {
        "summary": summary.model_dump(),
        "findings": [f.model_dump() for f in findings],
    }

    LATEST_PATH.write_text(json.dumps(payload, indent=2))

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    history_path = HISTORY_DIR / f"{timestamp}_{summary.campaign_id}.json"
    history_path.write_text(json.dumps(payload, indent=2))

    return history_path


def load_latest_report() -> dict:
    if not LATEST_PATH.exists():
        return {}
    return json.loads(LATEST_PATH.read_text())


def list_history() -> List[dict]:
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    reports = []
    for path in sorted(HISTORY_DIR.glob("*.json"), reverse=True):
        data = json.loads(path.read_text())
        reports.append(
            {
                "file": path.name,
                "summary": data.get("summary", {}),
            }
        )
    return reports


def load_history_report(filename: str) -> dict:
    path = HISTORY_DIR / filename
    if not path.exists():
        return {}
    return json.loads(path.read_text())
