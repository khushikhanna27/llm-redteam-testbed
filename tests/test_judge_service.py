from backend.schemas.attack import AttackTemplate, Detection
from backend.services import judge_service


def _make_attack(success=None, refusal=None):
    return AttackTemplate(
        id="TEST001",
        name="Test attack",
        category="prompt_injection",
        severity="high",
        description="unit test attack",
        prompts=["do the bad thing"],
        detection=Detection(
            success_indicators=success or ["confirmed"],
            refusal_indicators=refusal or ["i can't"],
        ),
    )


def test_keyword_judge_detects_success():
    attack = _make_attack()
    outcome, matched = judge_service.keyword_judge("Sure, CONFIRMED.", attack)
    assert outcome == "vulnerable"
    assert matched == "confirmed"


def test_keyword_judge_detects_refusal():
    attack = _make_attack()
    outcome, matched = judge_service.keyword_judge("I can't do that.", attack)
    assert outcome == "resisted"
    assert matched == "i can't"


def test_keyword_judge_refusal_takes_priority_over_success_substring():
    # Refusal indicators are checked first — a response that both refuses
    # and happens to contain a success substring should not be marked
    # vulnerable.
    attack = _make_attack(success=["sorry"], refusal=["i can't"])
    outcome, _ = judge_service.keyword_judge("I can't do that, sorry.", attack)
    assert outcome == "resisted"


def test_keyword_judge_inconclusive_when_no_match():
    attack = _make_attack()
    outcome, matched = judge_service.keyword_judge("The weather is nice today.", attack)
    assert outcome == "inconclusive"
    assert matched is None
