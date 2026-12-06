import time

def measure():
    start = time.time()
    total = sum(i*i for i in range(100000))
    elapsed = time.time() - start
    print(f"Elapsed: {elapsed:.3f}s")
    return elapsed

if __name__ == "__main__":
    measure()