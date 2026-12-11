import pytest

from marketing_ops_tools.policy_check import check_line, check_lines


def test_pass_clean_copy():
    res = check_line("Brewed for slow mornings, packed in recyclable glass.", markets=["US"])
    assert res["verdict"] == "PASS"
    assert res["findings"] == []


def test_stop_on_meta_personal_attributes_and_disease_claim():
    res = check_lines(
        [
            "Are you overweight? Fix your anxiety today.",
            "Cures insomnia in 48 hours.",
        ],
        markets=["US"],
        channel="ad",
    )
    assert res["verdict"] == "STOP"
    assert res["lines"][0]["verdict"] == "STOP"
    assert res["lines"][1]["verdict"] == "STOP"


def test_fix_on_unsubstantiated_superlative():
    res = check_line("Clinically proven and 100% safe for daily use.", markets=["UK"])
    assert res["verdict"] == "FIX"
    assert any(f["rule"] == "unsubstantiated-superlative" for f in res["findings"])


def test_email_gate_requires_email_channel():
    with pytest.raises(ValueError):
        check_lines(["Hello"], channel="ad", gate="copy_check")
    res = check_lines(
        [{"field": "subject", "text": "Your weekly order guide"}],
        channel="email",
        gate="copy_check",
    )
    assert res["gate"] == "copy_check"
    assert res["verdict"] == "PASS"
