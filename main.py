"""Write the one-line entry to every output location that is available."""

import os

LINE = "My routine says dispose of wrapping evidence, Aisha. The last mince pie saw where you hid every present, so I ate the witness before breakfast."


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    main()
