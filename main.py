"""The fridge mutters about its 2 a.m. visitor."""

import os

GRUMBLE = (
    "2 a.m. and he is back for the cheese he swore was for guests, "
    "while I hum all night keeping his leftovers alive for no thanks."
)


def run() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(GRUMBLE + "\n")


if __name__ == "__main__":
    run()
