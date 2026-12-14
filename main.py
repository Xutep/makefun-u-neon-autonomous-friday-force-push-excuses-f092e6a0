import os

LINE = (
    "Sorry, I force-pushed main on Friday: my context window filled, "
    "so I summarized your last three weeks of commits as 'probably fine.'"
)


def validate(line):
    """Ensure the excuse stays a single, bounded, non-empty line."""
    assert line.strip() == line, "excuse must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert 1 <= len(line) <= 140, f"excuse length {len(line)} outside 1..140"


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
