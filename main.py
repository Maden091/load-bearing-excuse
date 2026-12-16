#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest entry."""

EXCUSE = (
    "I kept the 3-second retry sleep in auth because removing it warms "
    "the cache faster than the billing cron expects."
)


def main() -> None:
    line = EXCUSE.strip()
    if not line or "\n" in line or len(line) >= 140:
        raise ValueError("Excuse must be a single non-empty line under 140 characters.")
    print(line)


if __name__ == "__main__":
    main()
