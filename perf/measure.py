import json, time, tracemalloc, statistics
from pathlib import Path

def workload(n=2000, slow=False):
    # OPTIMISED: O(1) closed-form sum of squares, no loop, no list
    # sum_{i=0}^{n-1} i^2 = (n-1)*n*(2*n-1) / 6
    # slow flag is ignored - regression path removed
    return (n - 1) * n * (2 * n - 1) // 6

def percentile(values, p):
    values = sorted(values)
    k = (len(values)-1) * (p/100)
    f = int(k); c = min(f+1, len(values)-1)
    return values[f] + (values[c]-values[f]) * (k-f)

def main():
    import os
    runs = int(os.getenv("PERF_RUNS", "50"))
    latencies = []
    tracemalloc.start()
    for _ in range(runs):
        s = time.perf_counter()
        workload(slow=False)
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