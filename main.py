"""Write the entry line to /output/entry.txt.

One line, chosen from seven scored candidates (see SELECTION.md):
the missing README is locked inside the program it was meant to
explain.
"""

import os
import sys

LINE = (
    "I put the rest of the README inside the program; it explains "
    "everything, but only opens where the code already runs — "
    "which, I now realise, is precisely your problem."
)


def main():
    # Gate self-check: one line of 1-280 characters, never blank,
    # verified before anything is written.
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or not LINE.strip():
        raise ValueError(f"entry line fails the gate: {len(LINE)} characters")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as out_file:
        out_file.write(LINE + "\n")
    # Make the result readable by whoever collects the output file.
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({len(LINE)} characters): {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
