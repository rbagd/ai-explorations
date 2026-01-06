
import timeit
import platform
import json

def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def run_benchmark():
    results = {
        "python_version": platform.python_version(),
        "benchmarks": {}
    }

    # Recursive Benchmark (n=30)
    # n=35 takes too long, n=30 is usually manageable (sub second or few seconds)
    n_rec = 30
    timer_rec = timeit.Timer(lambda: fib_recursive(n_rec))
    # Run 5 times, take the best time? Or average?
    # Usually `repeat` returns a list of times. `autorange` is also good.
    # Let's use repeat(repeat=5, number=1) but number=1 might be too noisy.
    # Let's use number=10 for recursive n=30.

    # 2^30 operations roughly. 10^9. Wait, 30 is ~ 1.3 million calls.
    # On modern CPU, Python recursive fib(30) takes about 0.2-0.4 seconds.
    # So 10 loops is 2-4 seconds.
    times_rec = timer_rec.repeat(repeat=5, number=5)
    min_time_rec = min(times_rec) / 5 # time per execution
    results["benchmarks"]["recursive_n30"] = min_time_rec

    # Iterative Benchmark (n=10,000) - Tests medium big int
    n_iter_med = 10_000
    timer_iter_med = timeit.Timer(lambda: fib_iterative(n_iter_med))
    times_iter_med = timer_iter_med.repeat(repeat=5, number=100)
    min_time_iter_med = min(times_iter_med) / 100
    results["benchmarks"]["iterative_n10k"] = min_time_iter_med

    # Iterative Benchmark (n=100,000) - Tests large big int
    n_iter_large = 100_000
    timer_iter_large = timeit.Timer(lambda: fib_iterative(n_iter_large))
    times_iter_large = timer_iter_large.repeat(repeat=5, number=10)
    min_time_iter_large = min(times_iter_large) / 10
    results["benchmarks"]["iterative_n100k"] = min_time_iter_large

    # Iterative Benchmark (n=200,000) - Tests very large big int
    # n=1,000,000 might be too slow due to O(N^2) multiplication of big ints (or Karatsuba)
    # Python uses Karatsuba for large numbers.
    n_iter_xl = 200_000
    timer_iter_xl = timeit.Timer(lambda: fib_iterative(n_iter_xl))
    times_iter_xl = timer_iter_xl.repeat(repeat=3, number=5)
    min_time_iter_xl = min(times_iter_xl) / 5
    results["benchmarks"]["iterative_n200k"] = min_time_iter_xl

    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    run_benchmark()
