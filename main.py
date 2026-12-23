"""Your Fridge Writes Your Dating Profile — one line, written by the fridge.

Pure Python stdlib. Writes the single entry line to /output/entry.txt
(falling back to ./entry.txt when /output is not writable locally).
"""

import os

LINE = (
    "Green flag: he buys spinach every Sunday full of hope; "
    "red flag: I throw it away every Saturday, untouched "
    "— I'm not his fridge, I'm a florist for his guilt."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
