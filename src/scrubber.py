from __future__ import annotations
import re
from dataclasses import dataclass
from src.vault import ReversibleVault


@dataclass(frozen=True)
class PatternRule:
    category: str
    pattern: re.Pattern[str]


# Ordered from most specific to least specific to avoid partial collisions.
RULES: list[PatternRule] = [
    # API Keys & Secrets
    PatternRule("API_KEY", re.compile(r"\b(?:sk-[a-zA-Z0-9_-]{20,}|AIza[0-9A-Za-z\-_]{35}|AKIA[0-9A-Z]{16})\b")),
    # Email Addresses
    PatternRule("EMAIL", re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b")),
    # Indian UPI IDs (e.g., name@okaxis, rahul@ybl, 9876543210@paytm)
    PatternRule("UPI_ID", re.compile(r"\b[a-zA-Z0-9.\-_]{2,256}@[a-zA-Z]{2,64}\b")),
    # Indian PAN Card (e.g., ABCDE1234F)
    PatternRule("PAN", re.compile(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b")),
    # Indian Aadhaar (12 digits, optional spaces or hyphens)
    PatternRule("AADHAAR", re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b")),
    # Credit/Debit Cards (13-16 digits with optional spaces/hyphens)
    PatternRule("CARD", re.compile(r"\b(?:\d{4}[\s-]?){3}\d{1,4}\b")),
    # Phone Numbers (India +91 / 10-digit mobile & generic international)
    PatternRule("PHONE", re.compile(r"(?<!\w)(?:\+91[\s-]?)?[6-9]\d{9}(?!\w)|\+\d{1,3}[\s-]?\d{6,12}(?!\w)")),
    # IPv4 Addresses
    PatternRule("IP_ADDR", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
]


def scrub_text(text: str, vault: ReversibleVault | None = None) -> tuple[str, ReversibleVault, int]:
    """
    Replace sensitive entities with reversible tokens.
    Returns: (scrubbed_text, vault, total_replacements)
    """
    if vault is None:
        vault = ReversibleVault()

    replacements = 0
    scrubbed = text

    for rule in RULES:
        def _replace(match: re.Match[str], cat: str = rule.category) -> str:
            nonlocal replacements
            raw = match.group(0)
            if raw.startswith("[") and raw.endswith("]"):
                return raw
            replacements += 1
            return vault.store(cat, raw)

        scrubbed = rule.pattern.sub(_replace, scrubbed)

    return scrubbed, vault, replacements
