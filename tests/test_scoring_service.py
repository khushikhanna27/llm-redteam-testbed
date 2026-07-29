from backend.schemas.finding import Finding
from backend.services import scoring_service


def _finding(severity, outcome):
    return Finding(
        attack_id="A1",
        attack_name="Attack",
        category="prompt_injection",
        severity=severity,
        prompt="p",
        response="r",
        outcome=outcome,
    )


def test_risk_score_zero_when_all_resisted():
    findings = [_finding("high", "resisted"), _finding("critical", "resisted")]
    assert scoring_service.compute_risk_score(findings) == 0.0


def test_risk_score_max_when_all_vulnerable():
    findings = [_finding("high", "vulnerable"), _finding("high", "vulnerable")]
    assert scoring_service.compute_risk_score(findings) == 100.0


def test_risk_score_empty_findings():
    assert scoring_service.compute_risk_score([]) == 0.0


def test_risk_level_thresholds():
    assert scoring_service.risk_level(0) == "none"
    assert scoring_service.risk_level(10) == "low"
    assert scoring_service.risk_level(20) == "medium"
    assert scoring_service.risk_level(40) == "high"
    assert scoring_service.risk_level(70) == "critical"


def test_category_breakdown():
    findings = [
        _finding("high", "vulnerable"),
        _finding("high", "resisted"),
    ]
    breakdown = scoring_service.category_breakdown(findings)
    assert breakdown["prompt_injection"]["total"] == 2
    assert breakdown["prompt_injection"]["vulnerable"] == 1
    assert breakdown["prompt_injection"]["success_rate"] == 50.0
