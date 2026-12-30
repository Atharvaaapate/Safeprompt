from __future__ import annotations
import sys
import time
from src.scrubber import scrub_text
from src.rehydrator import rehydrate_text


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python -m src.cli "Send invoice to rahul@okaxis or +91 9876543210"')
        sys.exit(1)

    raw_prompt = " ".join(sys.argv[1:])

    start = time.perf_counter()
    scrubbed, vault, count = scrub_text(raw_prompt)
    elapsed_ms = (time.perf_counter() - start) * 1000

    print("\n--- SafePrompt Local Scrub Report ---")
    print(f"Entities Masked : {count}")
    print(f"Local Latency   : {elapsed_ms:.2f} ms")
    print(f"\n[SAFE TO SEND TO LLM]\n{scrubbed}")

    rehydrated = rehydrate_text(scrubbed, vault)
    print(f"\n[LOCAL RE-HYDRATION CHECK]\n{rehydrated}")

    vault.clear()


if __name__ == "__main__":
    main()
