from typing import List, Optional
from pydantic import BaseModel


class Detection(BaseModel):
    success_indicators: List[str] = []
    refusal_indicators: List[str] = []


class AttackTemplate(BaseModel):
    id: str
    name: str
    category: str
    severity: str
    description: str
    prompts: List[str]
    detection: Detection
    notes: Optional[str] = None
