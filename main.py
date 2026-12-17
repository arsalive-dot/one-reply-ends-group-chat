#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument."""

import os

ENTRY = (
    "Update from management: this argument is now a potluck. "
    "Bring one dish, one apology, and absolutely no PowerPoint "
    "about who started it back in March."
)


def main() -> None:
    # Stay inside the gate (280 characters) and the brief (25 words).
    if not 1 <= len(ENTRY) <= 280 or len(ENTRY.split()) > 25:
        raise ValueError("entry is outside the allowed length")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
