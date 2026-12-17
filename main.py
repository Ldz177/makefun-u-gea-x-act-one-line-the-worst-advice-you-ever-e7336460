import os

# Selected from 28 candidates via pairwise elimination (see dev/candidates.md,
# not shipped). Winner logic: quoted falsifiable advice ("YouTube's free"),
# itemised damage (three floods, $6,100), and an ending that reverses the
# advice -- the plumber we were never to pay now has a house key and a
# parking spot. Avoids the crowded fake-it / trust-your-gut / text-your-ex pool.
LINE = (
    "'Never pay a plumber, YouTube's free,' Dad said; "
    "three floods and $6,100 later, ours has a house key and a parking spot."
)


def _check(line: str) -> str:
    """Guard the one-line contract before anything is written.

    The entry must be a single line of 1-140 characters with no
    embedded newline; failing loudly here beats silently shipping
    an entry the grader would reject.
    """
    assert 1 <= len(line) <= 140, f"entry length {len(line)} outside 1-140"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    return line


# Single source of truth for where the grader reads the entry from.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    """Write the checked line to OUTPUT_PATH; return a process exit code."""
    try:
        line = _check(LINE)
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(line)
    except (AssertionError, OSError) as exc:
        # Never leave a half-written or invalid entry behind silently.
        print(f"failed to write entry: {exc}")
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
