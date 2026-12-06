import json, time, tracemalloc, statistics
from pathlib import Path

def workload(n=2000, slow=False):
    # Simulates real work. slow=True = the regression for PR 1
    total = 0
    data = []
    for i in range(n):
        total += i * i
        data.append(i)
        if slow:
            # Deliberate slowdown: extra work + memory churn
            data.extend([x*x for x in range(200)])
    return total

def percentile(values, p):
    values = sorted(values)
    k = (len(values)-1) * (p/100)
    f = int(k); c = min(f+1, len(values)-1)
    return values[f] + (values[c]-values[f]) * (k-f)

def main():
    import os
    slow = os.getenv("PERF_SLOW", "0") == "1"
    runs = int(os.getenv("PERF_RUNS", "50"))
    latencies = []
    tracemalloc.start()
    for _ in range(runs):
        s = time.perf_counter()
        workload(slow=slow)
        latencies.append(time.perf_counter() - s)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    metrics = {
        "p95": percentile(latencies, 95),
        "p99": percentile(latencies, 99),
        "peak_memory_bytes": peak,
        "runs": runs,
    }
    Path("perf/metrics.json").write_text(json.dumps(metrics, indent=2))
    print(f"Metrics: {metrics}")

if __name__ == "__main__":
    main()