from fastapi import APIRouter, HTTPException

from backend.schemas.finding import Finding
from backend.services import explain_service, report_service, scoring_service

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/latest")
def latest_report():
    report = report_service.load_latest_report()
    if not report:
        raise HTTPException(status_code=404, detail="No campaign has been run yet")
    return report


@router.get("/history")
def history():
    return report_service.list_history()


@router.get("/history/{filename}")
def history_report(filename: str):
    report = report_service.load_history_report(filename)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report


@router.get("/latest/breakdown")
def latest_breakdown():
    report = report_service.load_latest_report()
    if not report:
        raise HTTPException(status_code=404, detail="No campaign has been run yet")
    findings = [Finding(**f) for f in report["findings"]]
    return scoring_service.category_breakdown(findings)


@router.post("/explain")
def explain(finding: Finding):
    return {"explanation": explain_service.explain_finding(finding)}
