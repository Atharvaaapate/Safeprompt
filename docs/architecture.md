# SafePrompt Architecture & Security Model

## Data Flow

```text
Raw Prompt (with sensitive data)
  -> 1. Deterministic Scrubber (ordered regex rules)
  -> 2. ReversibleVault (RAM-only dict; cleared immediately after re-hydration)
  -> 3. External LLM (receives ONLY safe tokens like [UPI_ID_1], [PAN_1])
  -> 4. Local Re-hydrator (restores original values on the user's machine)
```

## Security Guarantees (V1)
- **Zero Disk Persistence:** The `ReversibleVault` lives strictly in memory. Nothing is logged or written to disk.
- **Deterministic First:** Known structured identifiers (API keys, PAN, Aadhaar, UPI, email, phone, IP, cards) are masked locally before any network call.
- **Ordered Rule Matching:** Rules run from most specific (API keys, emails) to least specific (phones, IPs) to prevent partial token collisions.

## Honest Limitations (V1)
- Deterministic regex catches structured patterns well, but **unstructured free-text secrets** (e.g., internal project codenames or confidential strategy text with no recognizable format) are not yet detected. V2 plans to add an optional local NER/small-model pass.
