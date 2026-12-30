# SafePrompt

**Local-first, zero-retention PII scrubber and re-hydrator for LLMs.**

Before a prompt leaves your laptop for ChatGPT, Claude, or Gemini, SafePrompt masks sensitive data (API keys, emails, phones, cards, IP addresses, and Indian identifiers like **PAN**, **Aadhaar**, and **UPI IDs**) into safe placeholders like `[UPI_ID_1]`, keeps the mapping strictly in **RAM**, and re-hydrates the real values locally after the model replies.

---

## Quick Start

```bash
pip install -r requirements.txt

# Run the local dry-run CLI (zero API key required)
python -m src.cli "Client PAN ABCDE1234F, UPI rahul@okaxis, key sk-test1234567890abcdefghijklmnop"

# Run unit tests
pytest -v

# Run the evaluation benchmark
python evals/benchmark.py
```

---

## How It Works

```text
Raw Prompt -> Scrubber (local regex) -> ReversibleVault (RAM only) -> Safe Prompt to LLM -> Re-hydrator -> Clean Output
```

See `docs/architecture.md` for the threat model and design notes.

---

## Project Structure

```text
safeprompt/
├── .github/workflows/test.yml   # Automated CI (pytest + eval benchmark)
├── docs/architecture.md         # Security model & honest limitations
├── evals/
│   ├── test_cases.json          # Golden dataset of messy prompts
│   └── benchmark.py             # Recall, round-trip & latency benchmark
├── src/
│   ├── vault.py                 # RAM-only reversible token map
│   ├── scrubber.py              # Global + Indian PII pattern engine
│   ├── rehydrator.py            # Local placeholder restoration
│   └── cli.py                   # Zero-cost dry-run CLI
└── tests/
    └── test_scrubber.py         # Unit tests
```

---

## What V1 Does Not Catch (Honest Limitations)
V1 is intentionally deterministic and fast (zero external ML dependencies). It does **not** detect unstructured free-text secrets like internal codenames or client strategy notes without recognizable patterns. V2 will add an optional local NER pass.
