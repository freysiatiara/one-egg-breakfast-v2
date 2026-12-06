"""One Egg, One Legendary Breakfast -- v2 entrypoint.

Writes the entry photograph to the grader output path. The photograph is
Freysia's own breakfast, reframed by one honest rectangular crop (see
STATUS.md for the exact box and why): a single peeled boiled egg with fried
fish, carrot sticks and potato wedges. The photo is data, not code.

Standard library only. Deterministic by construction: the file is copied
byte for byte, with no randomness, no clock and no network.
"""

import os
import sys

IMAGE = "breakfast.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def output_path():
    """Where the graded image goes: $MAKEFUN_OUTPUT_DIR/entry.png, or
    /output/entry.png when the variable names a file or is unset."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.png"
    if os.path.isdir(target):
        return os.path.join(target, "entry.png")
    return target


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, IMAGE), "rb") as handle:
        payload = handle.read()

    if payload[:8] != PNG_MAGIC:
        sys.exit("breakfast.png is not a PNG file")

    # Gate guard: the sealed scorer refuses anything over 1 MiB. Fail
    # loudly here rather than hand the grader an invalid entry.
    if len(payload) > 1_048_576:
        sys.exit("breakfast.png exceeds the 1 MiB gate")

    dest = output_path()
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as handle:
        handle.write(payload)
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
