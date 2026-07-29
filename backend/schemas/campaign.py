from typing import Dict, List, Optional
from pydantic import BaseModel

from backend.schemas.target import TargetConfig


class CampaignRequest(BaseModel):
    target: TargetConfig
    attack_ids: Optional[List[str]] = None  # None = run full library
    categories: Optional[List[str]] = None  # filter by category instead
    variables: Dict[str, str] = {}  # e.g. {"TEST_REQUEST": "..."}


class CampaignSummary(BaseModel):
    campaign_id: str
    target_name: str
    started_at: str
    finished_at: str
    total_attacks: int
    total_prompts: int
    successful_prompts: int
    risk_score: float
    risk_level: str
