import time

# Simple perf gate - fail if dummy work takes too long
start = time.time()
total = sum(i*i for i in range(100000))
elapsed = time.time() - start
print(f"Perf check: {elapsed:.3f}s, total={total}")

# Pass if under 2 seconds
assert elapsed < 2.0, f"Perf regression: took {elapsed:.2f}s"
print("Perf gate PASSED")