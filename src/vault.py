from __future__ import annotations


class ReversibleVault:
    """In-memory, zero-persistence vault mapping real values to safe placeholders."""

    def __init__(self) -> None:
        self._value_to_token: dict[str, str] = {}
        self._token_to_value: dict[str, str] = {}
        self._counters: dict[str, int] = {}

    def store(self, category: str, value: str) -> str:
        """Store a sensitive value and return its deterministic placeholder token."""
        if value in self._value_to_token:
            return self._value_to_token[value]

        count = self._counters.get(category, 0) + 1
        self._counters[category] = count
        token = f"[{category}_{count}]"

        self._value_to_token[value] = token
        self._token_to_value[token] = value
        return token

    def lookup(self, token: str) -> str | None:
        """Look up the original sensitive value for a placeholder token."""
        return self._token_to_value.get(token)

    def items(self) -> dict[str, str]:
        """Return a shallow copy of token -> original value."""
        return dict(self._token_to_value)

    def clear(self) -> None:
        """Wipe all stored secrets from memory."""
        self._value_to_token.clear()
        self._token_to_value.clear()
        self._counters.clear()
