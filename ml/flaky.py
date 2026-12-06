import pandas as pd

df = pd.read_csv("ml/test_runs.csv")

# flakiness = pass rate between 5% and 95% (sometimes passes, sometimes fails)
summary = df.groupby("test")["result"].apply(lambda s: (s=="pass").mean()).reset_index()
summary.columns = ["test", "pass_rate"]
summary["fail_rate"] = 1 - summary["pass_rate"]
summary["flaky"] = (summary["pass_rate"] > 0.05) & (summary["pass_rate"] < 0.95)
print(summary.to_string(index=False))
print("\nFlaky tests:")
print(summary[summary["flaky"]]["test"].tolist())