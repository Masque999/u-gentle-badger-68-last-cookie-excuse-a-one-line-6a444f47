#!/usr/bin/env python3
"""Write one excuse for eating the last Christmas cookie.

The joke treats Santa as the real cookie thief: he is famous for
entering houses at night and eating cookies left out for him, so
eating the last one first becomes a rescue rather than a theft.
"""

import os
import sys

LINE = (
    "I only ate it to save it from Santa, a man famous for "
    "breaking into houses and eating other people's cookies."
)


def output_path() -> str:
    """Return the entry file path inside the grader output folder."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main() -> int:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-blank line")

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)

    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise IOError("entry.txt did not read back byte for byte")
    if written.decode("utf-8").strip() != LINE:
        raise IOError("entry.txt does not hold exactly the one line")

    print(LINE)
    print(f"characters: {len(LINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
