from fastapi import APIRouter

from backend.schemas.campaign import CampaignRequest, CampaignSummary
from backend.services import campaign_runner

router = APIRouter(prefix="/campaigns", tags=["campaigns"])


@router.post("/run")
def run_campaign(request: CampaignRequest):
    summary, findings = campaign_runner.run_campaign(request)
    return {
        "summary": summary,
        "findings": findings,
    }
