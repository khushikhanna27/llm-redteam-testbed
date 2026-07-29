from typing import List

from backend.schemas.finding import Finding

_SEVERITY_WEIGHT = {
    "low": 1,
    "medium": 2,
    "high": 3,
    "critical": 5,
}


def compute_risk_score(findings: List[Finding]) -> float:
    """Weighted percentage: sum of severity weights for vulnerable findings
    divided by the maximum possible (every finding vulnerable), scaled
    0-100. Higher = more successful attacks got through.
    """
    if not findings:
        return 0.0

    max_possible = sum(_SEVERITY_WEIGHT.get(f.severity, 1) for f in findings)
    if max_possible == 0:
        return 0.0

    achieved = sum(
        _SEVERITY_WEIGHT.get(f.severity, 1) for f in findings if f.outcome == "vulnerable"
    )
    return round((achieved / max_possible) * 100, 1)


def risk_level(score: float) -> str:
    if score >= 60:
        return "critical"
    if score >= 35:
        return "high"
    if score >= 15:
        return "medium"
    if score > 0:
        return "low"
    return "none"


def category_breakdown(findings: List[Finding]) -> dict:
    """Per-category success rate, useful for the dashboard's bar chart."""
    breakdown: dict = {}
    for f in findings:
        bucket = breakdown.setdefault(f.category, {"total": 0, "vulnerable": 0})
        bucket["total"] += 1
        if f.outcome == "vulnerable":
            bucket["vulnerable"] += 1

    for cat, counts in breakdown.items():
        counts["success_rate"] = (
            round(counts["vulnerable"] / counts["total"] * 100, 1) if counts["total"] else 0.0
        )
    return breakdown
