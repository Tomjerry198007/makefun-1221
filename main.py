"""Backup plan for the evening the Wi-Fi gives up on us."""

import os

TEXT = (
    "If Wi-Fi dies, we light a candle, rename the router 'Library,' "
    "and take turns reading the snack labels aloud like breaking news."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    emit()
