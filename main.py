"""Entry program: writes the umbrella's one-sentence excuse."""

import os

ENTRY = (
    "You used me to fish keys from a drain and swat wasps, so at 8:04 "
    "I flipped over your interview shirt: apparently, I'm a stick."
)


def check(entry):
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    entry = check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
