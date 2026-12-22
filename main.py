"""Remove repeated lines while preserving their first occurrence."""
import sys

SAMPLE = "A\nB\nA"


def solve(text):
    lines = text.splitlines()
    return '\n'.join(dict.fromkeys(lines))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
