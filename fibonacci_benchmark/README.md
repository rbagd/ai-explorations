# Fibonacci Benchmark Report: Python 3.10 vs Python 3.14

## Objective
The goal of this benchmark is to compare the performance of Fibonacci sequence computation between **Python 3.10.16** and **Python 3.14.0** (Alpha).

## Methodology
The benchmark includes two types of implementations:
1.  **Recursive Implementation (Naive):** Computes `fib(30)`. This tests function call overhead and recursion handling. The time complexity is exponential $O(2^n)$.
2.  **Iterative Implementation:** Computes `fib(n)` for $n=10,000$, $100,000$, and $200,000$. This primarily tests integer arithmetic performance, specifically with large integers (BigInt). The time complexity is linear $O(n)$, but the cost of arithmetic operations grows with the size of the numbers.

## Results

| Benchmark | Input Size (n) | Python 3.10.16 (s) | Python 3.14.0 (s) | Difference |
| :--- | :--- | :--- | :--- | :--- |
| **Recursive** | 30 | 0.4005 | 0.1916 | **-52.16%** (Faster) |
| **Iterative** | 10,000 | 0.0020 | 0.0022 | +10.00% (Slower) |
| **Iterative** | 100,000 | 0.1157 | 0.1255 | +8.47% (Slower) |
| **Iterative** | 200,000 | 0.4432 | 0.4855 | +9.54% (Slower) |

*Note: Time is in seconds per execution (lower is better).*

## Analysis

### Recursive Performance
**Python 3.14 is significantly faster (~2x)** than Python 3.10 in the recursive benchmark.
This dramatic improvement is likely due to optimizations in the Python interpreter in recent versions (3.11+ introduced the "Faster CPython" project). Specialized adaptive bytecode interpreter and faster function calls contribute to this speedup.

### Iterative (BigInt) Performance
**Python 3.10 appears slightly faster (~8-10%)** than Python 3.14 in the iterative benchmarks involving large integers.
Since this benchmark is dominated by Big Int addition, this suggests that the overhead or implementation of large integer arithmetic in the development version of 3.14 might have slightly regressed or hasn't been fully optimized yet compared to the stable 3.10 release. Alternatively, it could be due to differences in the build configuration or compiler used (GCC versions, flags) since these were built via `pyenv` in this environment.

## Conclusion
For recursive algorithms or code heavy on function calls and control flow, **Python 3.14** offers a massive performance boost over Python 3.10. However, for raw number crunching with very large integers, Python 3.10 currently holds a slight edge in this environment.
