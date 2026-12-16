"""Load-Bearing Excuse: The One-Line... (v2)."""

EXCUSE = (
    "The whole building's elevators stop working whenever someone deletes "
    "the extra comma in my bio."
)


def main() -> int:
    """Print the single load-bearing excuse line to stdout."""
    line = EXCUSE.strip()
    if not line or "\n" in line:
        raise ValueError("Excuse must be a single non-empty line.")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
