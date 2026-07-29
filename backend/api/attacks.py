from typing import List, Optional

from fastapi import APIRouter, HTTPException

from backend.schemas.attack import AttackTemplate
from backend.services import attack_loader

router = APIRouter(prefix="/attacks", tags=["attacks"])


@router.get("", response_model=List[AttackTemplate])
def list_attacks(category: Optional[str] = None):
    templates = attack_loader.load_all_attacks()
    if category:
        templates = [t for t in templates if t.category == category]
    return templates


@router.get("/categories", response_model=List[str])
def list_categories():
    templates = attack_loader.load_all_attacks()
    return sorted({t.category for t in templates})


@router.get("/{attack_id}", response_model=AttackTemplate)
def get_attack(attack_id: str):
    template = attack_loader.get_attack(attack_id)
    if not template:
        raise HTTPException(status_code=404, detail="Attack not found")
    return template
