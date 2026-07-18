# fib-test-1

A small Python script for generating Fibonacci numbers, plus a handful of alternative implementations for comparing how they perform.

This work is based on Rob Conery's [Creating a Masterpiece with Claude Code](https://ai.bigmachine.io/c/videos/creating-a-masterpiece-with-claude-code).

## Usage

Generate the first N Fibonacci numbers:

```
python3 fibonacci.py 10
```

Or run it without an argument and it will prompt you:

```
python3 fibonacci.py
```

Compare the runtime of different ways of computing a single Fibonacci
number (naive recursion, memoized recursion, matrix power / fast doubling,
and Binet's closed form) across a range of `n`:

```
python3 fibonacci.py --benchmark
```

## Implementations

- `fibonacci(count)` — the default iterative generator, used by the CLI above.
- `fibonacci_recursive(n)` — the textbook recursive definition. Exponential time.
- `fibonacci_recursive_memoized(n)` — the same recursion, cached. Linear time.
- `fibonacci_matrix_power(n)` — fast doubling. Logarithmic time.
- `fibonacci_binet(n)` — closed form using the golden ratio. Constant time,
  but loses precision (and eventually overflows) for large `n` because it's
  computed in floating point.

## Requirements

Python 3, standard library only.
