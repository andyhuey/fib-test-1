import sys


def fibonacci(n):
    current, next_value = 0, 1
    for _ in range(n):
        yield current
        current, next_value = next_value, current + next_value


if __name__ == "__main__":
    if len(sys.argv) > 1:
        n = int(sys.argv[1])
    else:
        n = int(input("How many Fibonacci numbers? "))
    print(list(fibonacci(n)))
