"""One-star review, written by the cat.

make.fun bounty: u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91

Writes the champion review verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it to stdout. Deterministic, stdlib only,
no network, no file reads, no secrets -- the entry is a fixed string,
and the program's only job is to deliver it unchanged.
"""

import os
from pathlib import Path

# Tournament champion (see ENTRY-STATUS.md): the cat warmed the chair for
# six hours, got sat on, and is now pursuing custody. 122 characters,
# 25 words -- inside the gate's 1-130 characters and roughly 20 words.
ENTRY = (
    "One star. I warmed his chair for six hours. "
    "He sat on me and called it 'ergonomic.' "
    "I have filed for custody of the chair."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
