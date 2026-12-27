import os
import sys

from rowcheck import __version__
from rowcheck.core import compare_counts


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python -m rowcheck SOURCE_COUNT TARGET_COUNT")
        return 2

    result = compare_counts(int(sys.argv[1]), int(sys.argv[2]))
    env = os.getenv("APP_ENV", "local")
    print(f"env={env} version={__version__} result={result}")
    return 0 if result == "MATCH" else 1


if __name__ == "__main__":
    sys.exit(main())
