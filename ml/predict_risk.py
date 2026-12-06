import subprocess, sys
FEATURES = ["files_changed", "lines_changed", "deps_updated", "test_duration_trend", "author_recent_commits"]
# Get changed files in this PR vs main
try:
    diff = subprocess.check_output(["git", "diff", "--name-only", "origin/main...HEAD"], text=True)
except:
    diff = ""

files = [f for f in diff.splitlines() if f.strip()]
num_files = len(files)
print(f"Changed files: {num_files}")

# Simple rule-based risk (works even without ML model)
if num_files >= 5 or any("inventory" in f or "orders" in f for f in files):
    level = "HIGH"
else:
    level = "LOW"

print(f"Risk: {level}")
print(f"Files: {', '.join(files) if files else 'none'}")
print(f"Recommendation: {'Run full test suite' if level=='HIGH' else 'Run core tests only'}")