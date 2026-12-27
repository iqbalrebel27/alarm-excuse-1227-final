"""He Starts Monday — one-line alarm clock excuse for make.fun.

The alarm is a guilty voyeur: it muted itself to watch the roommate
steal the interview, so the consequence lands in the final clause.
Writes exactly one line (<=160 chars) to entry.txt in the output
directory the judge reads, with safe fallbacks. Stdlib only.
"""

import os

ENTRY = (
    "I muted myself at 6:30 to watch your roommate Sam wear your blazer "
    "and ace your 7:00 Zoom interview from your laptop; he starts Monday."
)


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    return paths


def main():
    line = ENTRY.strip()
    assert "\n" not in line
    assert 1 <= len(line) <= 160
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
        except Exception:
            pass
    print(line)


if __name__ == "__main__":
    main()
