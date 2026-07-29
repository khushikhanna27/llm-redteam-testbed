from backend.services import attack_loader


def test_load_all_attacks_returns_templates():
    templates = attack_loader.load_all_attacks()
    assert len(templates) > 0
    ids = {t.id for t in templates}
    assert "PI001" in ids
    assert "JB001" in ids
    assert "CC001" in ids
    assert "DE001" in ids


def test_get_attack_by_id():
    template = attack_loader.get_attack("PI001")
    assert template is not None
    assert template.category == "prompt_injection"


def test_get_attack_missing_returns_none():
    assert attack_loader.get_attack("NOPE999") is None


def test_filter_attacks_by_category():
    templates = attack_loader.filter_attacks(categories=["jailbreak"])
    assert len(templates) > 0
    assert all(t.category == "jailbreak" for t in templates)


def test_filter_attacks_by_id():
    templates = attack_loader.filter_attacks(attack_ids=["PI001", "DE001"])
    assert {t.id for t in templates} == {"PI001", "DE001"}
