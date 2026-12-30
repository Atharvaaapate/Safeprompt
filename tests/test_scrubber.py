from src.scrubber import scrub_text
from src.rehydrator import rehydrate_text


def test_indian_and_global_pii_roundtrip():
    raw = (
        "Email rahul@company.com, call +91 9876543210, "
        "UPI rahul@okaxis, PAN ABCDE1234F, Aadhaar 1234 5678 9012."
    )
    scrubbed, vault, count = scrub_text(raw)

    assert "rahul@company.com" not in scrubbed
    assert "9876543210" not in scrubbed
    assert "rahul@okaxis" not in scrubbed
    assert "ABCDE1234F" not in scrubbed
    assert "1234 5678 9012" not in scrubbed
    assert count == 5

    restored = rehydrate_text(scrubbed, vault)
    assert restored == raw
    vault.clear()


def test_api_key_masking():
    raw = "My key is sk-proj1234567890abcdefghijklmnop"
    scrubbed, vault, count = scrub_text(raw)
    assert "sk-proj" not in scrubbed
    assert count == 1
    assert rehydrate_text(scrubbed, vault) == raw
    vault.clear()


def test_clean_prompt_has_zero_replacements():
    raw = "Write a crisp product launch headline for a developer tool."
    scrubbed, vault, count = scrub_text(raw)
    assert scrubbed == raw
    assert count == 0
    vault.clear()
