"""Write one original line about the song stuck on repeat in your head.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
one line, 1-200 characters.
"""

import os

ENTRY = (
    "The song on repeat in my head is a chorus I only half remember, "
    "so I hum the missing words in the shower, invent a new bridge in "
    "the elevator, and wake at 3 a.m. singing the made-up version."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {out_path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
