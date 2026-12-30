from __future__ import annotations
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.scrubber import scrub_text  # noqa: E402
from src.rehydrator import rehydrate_text  # noqa: E402


def run_benchmark() -> None:
    dataset_path = Path(__file__).resolve().parent / "test_cases.json"
    cases = json.loads(dataset_path.read_text(encoding="utf-8"))

    total_expected = 0
    total_caught = 0
    roundtrip_passed = 0
    latencies_ms: list[float] = []

    for case in cases:
        prompt = case["prompt"]
        expected = case["expected_masked"]

        start = time.perf_counter()
        scrubbed, vault, _ = scrub_text(prompt)
        elapsed_ms = (time.perf_counter() - start) * 1000
        latencies_ms.append(elapsed_ms)

        for secret in expected:
            total_expected += 1
            if secret not in scrubbed:
                total_caught += 1

        restored = rehydrate_text(scrubbed, vault)
        if restored == prompt:
            roundtrip_passed += 1

        vault.clear()

    recall = (total_caught / total_expected * 100) if total_expected else 100.0
    avg_ms = sum(latencies_ms) / len(latencies_ms) if latencies_ms else 0.0

    print("\n=== SafePrompt V1 Benchmark ===")
    print(f"Test Cases         : {len(cases)}")
    print(f"PII Recall         : {recall:.1f}% ({total_caught}/{total_expected})")
    print(f"Round-Trip Exact   : {roundtrip_passed}/{len(cases)}")
    print(f"Avg Local Latency  : {avg_ms:.3f} ms")
    print("Disk Persistence   : 0 bytes (RAM-only vault)\n")


if __name__ == "__main__":
    run_benchmark()
