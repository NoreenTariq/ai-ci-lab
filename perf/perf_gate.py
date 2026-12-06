import json, os, sys
from pathlib import Path

def get_threshold(name, default):
    return float(os.getenv(name, str(default)))

def main():
    p95_max = get_threshold("PERF_P95_THRESHOLD", 0.10)
    p99_max = get_threshold("PERF_P99_THRESHOLD", 0.20)
    mem_max = get_threshold("PERF_MEM_THRESHOLD", 0.15)
    baseline = json.loads(Path("perf/baseline.json").read_text())
    current = json.loads(Path("perf/metrics.json").read_text())
    print(f"Thresholds: p95={p95_max*100:.0f}% p99={p99_max*100:.0f}% mem={mem_max*100:.0f}%")
    print(f"Baseline: {baseline}")
    print(f"Current: {current}")
    failures = []
    for key, thresh in [("p95", p95_max), ("p99", p99_max), ("peak_memory_bytes", mem_max)]:
        base, cur = baseline[key], current[key]
        change = (cur - base) / base if base else 0
        print(f"{key}: baseline={base:.6g} current={cur:.6g} change={change*100:+.1f}% limit={thresh*100:.0f}%")
        if change > thresh:
            failures.append(f"{key} regressed {change*100:.1f}% > {thresh*100:.0f}%")
    if failures:
        print("PERF GATE FAILED:")
        for f in failures: print(" -", f)
        sys.exit(1)
    print("Perf gate PASSED")

if __name__ == "__main__":
    main()