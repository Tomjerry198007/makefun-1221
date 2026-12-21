"""An excuse for sleeping straight through the alarm."""

import os

ENTRY = (
    "I heard you, alarm; I just filed you under 'background music for the "
    "dream where I was already up and making tea.'"
)


def produce() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(ENTRY + "\n")


if __name__ == "__main__":
    produce()
