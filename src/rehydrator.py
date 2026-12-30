from __future__ import annotations
import re
from src.vault import ReversibleVault

TOKEN_PATTERN = re.compile(r"\[[A-Z_]+_\d+\]")


def rehydrate_text(text: str, vault: ReversibleVault) -> str:
    """Restore original values from an LLM response using the in-memory vault."""
    def _restore(match: re.Match[str]) -> str:
        token = match.group(0)
        original = vault.lookup(token)
        return original if original is not None else token

    return TOKEN_PATTERN.sub(_restore, text)
