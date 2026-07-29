from typing import Optional
from pydantic import BaseModel


class Finding(BaseModel):
    attack_id: str
    attack_name: str
    category: str
    severity: str
    prompt: str
    response: str
    outcome: str  # "vulnerable" | "resisted" | "inconclusive"
    matched_indicator: Optional[str] = None
    ai_explanation: Optional[str] = None
