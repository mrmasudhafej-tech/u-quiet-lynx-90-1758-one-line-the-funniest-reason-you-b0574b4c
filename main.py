"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single one-line excuse for running late to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 200 characters, so the line is
kept short, stands alone, and lands its twist at the very end.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 my dog buried my keys as a savings plan "
    "and only accepts cheese as a withdrawal fee."
)


def main() -> None:
    # The gate is 1..200 characters of UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs outside the grader sandbox may not own /output;
        # fall back to a local output folder so the line can be checked.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
