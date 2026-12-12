"""Tip: the laundry chair is a wardrobe now, and you are its manager."""

from os import environ, makedirs
from os.path import join

TIP = "Tip: if you put the laundry on the chair instead of folding it, the chair becomes a wardrobe and you become its exhausted manager."
MAX_CHARS = 160
MAX_WORDS = 25


def emit():
    if len(TIP) > MAX_CHARS or len(TIP.split()) > MAX_WORDS or "\n" in TIP:
        raise ValueError("tip exceeds the character or word cap, or contains a newline")
        output_dir = environ.get("OUTPUT_DIR", "/output")
        makedirs(output_dir, exist_ok=True)
        with open(join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TIP)


if __name__ == "__main__":
    emit()
