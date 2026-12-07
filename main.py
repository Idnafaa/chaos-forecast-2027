"""The 2027 Chaos Forecast Open entry.

Writes a single forecast line (at most 140 characters) to /output/entry.txt:
a concrete checkout scene from June 2027, with two hard numbers tracing the
crisis to prices and credit, and a line a cashier would actually say aloud.

The gate refuses anything that is not UTF-8 text of 1 to 140 characters,
not only white space, so the line is validated against exactly those limits
before it is written; a bad line fails loudly instead of shipping invalid.
"""

import os

LINE = (
    "June 2027: eggs hit $18 a dozen, the ATM caps you at $40 a day, "
    "and the cashier says, 'Sir, everyone's card is declining today.'"
)

MAX_CHARS = 140

# The grader runs this with cwd="/" on a read-only filesystem, the repo
# mounted read-only at /bot, and only the output directory writable.
# It sets OUTPUT_DIR; default to /output when it is not set. Never write
# to a relative path or to the script's own directory.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def validate(line):
    """Check the forecast against the gate: 1-140 chars, one line, non-blank."""
    if not line or not line.strip():
        raise ValueError("forecast line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("forecast line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "forecast line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
