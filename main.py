import os
from pathlib import Path

ENTRY_LINE = "My routine says dispose of wrapping evidence, Aisha. The last mince pie had seen every present, so I ate the witness before breakfast."


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(Path(output_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("./output/entry.txt"))
    return paths


def write_entry():
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY_LINE + "\n", encoding="utf-8")
        except Exception:
            continue


if __name__ == "__main__":
    write_entry()
