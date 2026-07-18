import argparse
import math
import sys
import time
from functools import lru_cache


def fibonacci(count):
    current, next_value = 0, 1
    for _ in range(count):
        yield current
        current, next_value = next_value, current + next_value


def fibonacci_recursive(n):
    if n < 2:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


@lru_cache(maxsize=None)
def fibonacci_recursive_memoized(n):
    if n < 2:
        return n
    return fibonacci_recursive_memoized(n - 1) + fibonacci_recursive_memoized(n - 2)


def fibonacci_matrix_power(n):
    # Fast doubling: derives F(2k) and F(2k+1) from F(k) and F(k+1),
    # halving the problem size each step instead of shrinking it by one.
    def doubled_pair(k):
        if k == 0:
            return (0, 1)
        f_k, f_k_plus_1 = doubled_pair(k >> 1)
        f_2k = f_k * (2 * f_k_plus_1 - f_k)
        f_2k_plus_1 = f_k * f_k + f_k_plus_1 * f_k_plus_1
        if k & 1:
            return (f_2k_plus_1, f_2k + f_2k_plus_1)
        return (f_2k, f_2k_plus_1)

    return doubled_pair(n)[0]


def fibonacci_binet(n):
    # Closed form via the golden ratio and its conjugate. Exact in real-number
    # math, but float rounding makes this diverge from the true value once n
    # climbs into the 70s, since it depends on irrational square roots.
    golden_ratio = (1 + math.sqrt(5)) / 2
    conjugate_ratio = (1 - math.sqrt(5)) / 2
    return round((golden_ratio**n - conjugate_ratio**n) / math.sqrt(5))


BENCHMARK_IMPLEMENTATIONS = [
    ("naive", "recursive, no caching", fibonacci_recursive),
    ("memoized", "recursive, cached", fibonacci_recursive_memoized),
    ("doubling", "matrix power / fast doubling", fibonacci_matrix_power),
    ("binet", "closed form", fibonacci_binet),
]


def benchmark(n_values):
    implementations = [(short_name, fn) for short_name, _, fn in BENCHMARK_IMPLEMENTATIONS]
    naive_cutoff = 30  # naive recursion is exponential; larger n takes minutes

    # Memoized recursion is still one stack frame per call, so it needs a
    # deeper limit than Python's default 1000 once n grows past that.
    original_recursion_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(max(original_recursion_limit, max(n_values) + 100))

    rows = []
    try:
        for n in n_values:
            timings = {}
            for name, implementation in implementations:
                if name == "naive" and n > naive_cutoff:
                    timings[name] = "too slow"
                    continue
                started_at = time.perf_counter()
                try:
                    implementation(n)
                    timings[name] = time.perf_counter() - started_at
                except OverflowError:
                    # Binet's formula computes golden_ratio ** n as a float,
                    # which overflows once n is in the low thousands even
                    # though the true Fibonacci number is a perfectly
                    # ordinary (if huge) integer.
                    timings[name] = "overflow"
            rows.append((n, timings))
    finally:
        sys.setrecursionlimit(original_recursion_limit)
    return rows


COLUMN_WIDTH = 10


def print_benchmark(n_values):
    rows = benchmark(n_values)
    implementation_names = [name for name, _ in rows[0][1].items()]

    for short_name, description, _ in BENCHMARK_IMPLEMENTATIONS:
        print(f"{short_name:>{COLUMN_WIDTH}} = {description}")
    print()

    header = f"{'n':>6} | " + " | ".join(f"{name:>{COLUMN_WIDTH}}" for name in implementation_names)
    print(header)
    print("-" * len(header))
    for n, timings in rows:
        cells = []
        for name in implementation_names:
            seconds = timings[name]
            cell = seconds if isinstance(seconds, str) else f"{seconds:.6f}"
            cells.append(f"{cell:>{COLUMN_WIDTH}}")
        print(f"{n:>6} | " + " | ".join(cells))


def main():
    parser = argparse.ArgumentParser(description="Generate or benchmark Fibonacci sequences.")
    parser.add_argument("count", nargs="?", type=int, help="how many Fibonacci numbers to generate")
    parser.add_argument(
        "--benchmark",
        action="store_true",
        help="compare the runtime of naive recursive, memoized, matrix-power, and Binet implementations",
    )
    args = parser.parse_args()

    if args.benchmark:
        print_benchmark(n_values=[10, 20, 30, 500, 5000])
        return

    count = args.count if args.count is not None else int(input("How many Fibonacci numbers? "))
    print(list(fibonacci(count)))


if __name__ == "__main__":
    main()
