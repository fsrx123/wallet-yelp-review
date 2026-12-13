"""Write the wallet's one-line Yelp review to entry.txt.

The entry is a single line of at most 199 characters. It is written
with no trailing newline to the directory named by the
MAKEFUN_OUTPUT_DIR environment variable when that variable is set,
and to a local ``output/`` directory otherwise.
"""

import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ — He keeps me in his back pocket like a folding chair "
    "for his spine, feeds me one crumpled receipt and a loyalty card "
    "for a shop that closed in 2019, then acts shocked I'm empty."
)


def output_dir() -> Path:
    """Return the directory that should receive entry.txt."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("output")


def main() -> None:
    """Validate the entry, then write it as the only output file."""
    if not ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a non-empty single line")
    if len(ENTRY) > 199:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 199")

    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so no newline translation can alter the entry.
    (destination / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
