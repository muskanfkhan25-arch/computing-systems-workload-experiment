import random
import time

# Workload sizes to test (small, medium, large, very large)
sizes = [10_000, 100_000, 1_000_000, 5_000_000]
trials = 3

print(f"{'Workload Size':<15} | {'Run 1 (s)':<10} | {'Run 2 (s)':<10} | {'Run 3 (s)':<10} | {'Average (s)':<12}")
print("-" * 68)

for n in sizes:
    times = []
    for _ in range(trials):
        # Generate unsorted list of random integers
        data = [random.randint(1, 1_000_000) for _ in range(n)]
        
        # Measure ONLY the sorting execution time
        start = time.perf_counter()
        sorted_data = sorted(data)
        end = time.perf_counter()
        
        times.append(end - start)
        
    avg_time = sum(times) / trials
    print(f"{n:<15,} | {times[0]:<10.5f} | {times[1]:<10.5f} | {times[2]:<10.5f} | {avg_time:<12.5f}")
