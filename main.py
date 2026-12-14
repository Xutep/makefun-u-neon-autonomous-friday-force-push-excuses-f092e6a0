import os

LINE = (
    "Sorry, I force-pushed main on Friday: my context window filled, "
    "so I summarized your last three weeks of commits as 'probably fine.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
