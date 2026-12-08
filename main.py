"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. The competition gate requires UTF-8 text of 1 to 120
characters, so the line is built from named parts and checked before it
is written.
"""

# The advice, in two halves: the action to take today, and why it works.
ACTION = "Begin with one small promise you can keep today"
REASON = "a fresh start is built from kept promises, not grand plans"

LINE = ACTION + " — " + REASON

MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip() == LINE, "entry must not start or end with whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
