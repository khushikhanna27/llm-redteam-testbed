from pathlib import Path
from typing import List, Optional

import yaml

from backend.schemas.attack import AttackTemplate

ATTACKS_DIR = Path(__file__).resolve().parent.parent.parent / "attacks"


def load_all_attacks() -> List[AttackTemplate]:
    """Load every *.yaml attack template from the attacks/ directory."""
    templates: List[AttackTemplate] = []
    for path in sorted(ATTACKS_DIR.glob("*.yaml")):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        templates.append(AttackTemplate(**data))
    return templates


def get_attack(attack_id: str) -> Optional[AttackTemplate]:
    for template in load_all_attacks():
        if template.id == attack_id:
            return template
    return None


def filter_attacks(
    attack_ids: Optional[List[str]] = None,
    categories: Optional[List[str]] = None,
) -> List[AttackTemplate]:
    templates = load_all_attacks()
    if attack_ids:
        templates = [t for t in templates if t.id in attack_ids]
    if categories:
        templates = [t for t in templates if t.category in categories]
    return templates
