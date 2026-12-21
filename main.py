"""Negotiating five more minutes with the alarm clock."""

from pathlib import Path

EXCUSE = (
    "Five more minutes, alarm: I was mid-dream being promoted, and waking "
    "up now would be quitting before the corner office."
)


def write_entry() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
