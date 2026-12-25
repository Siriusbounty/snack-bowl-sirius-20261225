#!/usr/bin/env python3
"""One bowl, five minutes: a high-protein snack with no cooking.

Writes exactly one line to /output/entry.txt.
"""

import os

# Cottage cheese and pumpkin seeds carry the protein; the vegetables,
# lemon zest, and chili keep a five-minute bowl from tasting like a chore.
LINE = (
    "Fold 200g cottage cheese with cherry tomatoes, cucumber, lemon zest, "
    "chili flakes and 2 tbsp pumpkin seeds—about 27g protein, no cooking, "
    "one spoon."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
