import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600
df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": rng.normal(1.0, 0.4, n),
    "author_recent_commits": rng.integers(0, 30, n),
})

# failure score grows with every feature
score = (0.04 * df["files_changed"] + 0.0015 * df["lines_changed"]
         + 0.25 * df["deps_updated"] + 0.6 * df["test_duration_trend"]
         + 0.03 * df["author_recent_commits"] - 3.8
         + rng.normal(0, 0.5, n))

prob = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < prob).astype(int)
df.to_csv("ml/build_history.csv", index=False)

# test_runs.csv - 5 tests x 20 runs
rows = []
probs = {"test_parse_orders": 0.0, "test_order_total": 0.0,
         "test_bad_line": 0.35, "test_add_stock": 0.0, "test_low_stock": 0.45}
for test, p in probs.items():
    for run in range(1, 21):
        result = "fail" if rng.random() < p else "pass"
        rows.append({"test": test, "run": run, "result": result})
pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)
print("Done - build_history.csv and test_runs.csv created")