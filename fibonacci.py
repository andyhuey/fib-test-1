import sys


def fibonacci(count):
    current, next_value = 0, 1
    for _ in range(count):
        yield current
        current, next_value = next_value, current + next_value


def main():
    if len(sys.argv) > 1:
        count = int(sys.argv[1])
    else:
        count = int(input("How many Fibonacci numbers? "))
    print(list(fibonacci(count)))


if __name__ == "__main__":
    main()
