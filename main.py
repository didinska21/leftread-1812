"""Left on read: one sentence.

Writes the entry line to /output/entry.txt, byte-exact, no trailing newline.
"""

import os

LINE = "I read it, drafted a reply so honest I had to wait for a less honest mood, and then the mood never clocked in."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
