"""A windowsill plant delivers its quiet resignation."""

from pathlib import Path

LINE = (
    "I have stopped reaching for the sun; it only ever showed me the dust, "
    "the closed window, and you watering the fake plant with more care."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
