import time

start = time.perf_counter()
total = sum(i * i for i in range(20_000_000))
elapsed = time.perf_counter() - start
print(f"Result: {total}")
print(f"Time: {elapsed:.3f}s")