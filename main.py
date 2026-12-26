"""Blame the Robot: the mince pie excuse, written to entry.txt."""

import os

LINE = (
    "My routine says dispose of wrapping evidence, Aisha. "
    "The last mince pie saw where you hid every present, "
    "so I ate the witness before you woke."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    folders = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"]
    for folder in folders:
        if not folder:
            continue
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
