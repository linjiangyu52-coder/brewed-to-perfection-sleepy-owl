"""Brewed to Perfection: a sleepy owl barista's first latte art.

The picture: a tiny owl in a cream cafe apron, one eye half-shut and
feathers ruffled, yawning as it pours steamed milk into a big ceramic
mug -- revealing a hilariously crooked, lopsided latte-art heart.

This program writes that picture to /output/entry.png for the judge,
checking the shipped image is a whole JPEG within the size cap first.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "owl.jpg")
TARGET = "/output/entry.png"
MAX_BYTES = 1_048_576  # scorer cap: at most 1 MiB


def check_image(path):
    """Return the file size, or raise if it is not a usable JPEG."""
    with open(path, "rb") as handle:
        head = handle.read(3)
        handle.seek(-2, os.SEEK_END)
        tail = handle.read(2)
    if head != b"\xff\xd8\xff" or tail != b"\xff\xd9":
        raise ValueError(f"{path} is not a complete JPEG")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the 1 MiB cap")
    return size


def main():
    try:
        size = check_image(SOURCE)
    except (OSError, ValueError) as error:
        print(f"entry image problem: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({size} bytes): one sleepy owl, one crooked heart")
    return 0


if __name__ == "__main__":
    sys.exit(main())
