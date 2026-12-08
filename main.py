#!/usr/bin/env python3
"""The Office One-Liner Open — one joke about office life.

Writes a single office joke (1-280 UTF-8 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default ./output/entry.txt).

The joke: a photocopier that remembers every document it ever copied
prints the narrator's old resignation letter and slides it to the
manager. Specific object, concrete scene, surprising mechanism, exact
numbers, a named witness, and a second beat.
"""

import os

MAX_CHARS = 280

JOKE = (
    "The photocopier remembers every document it has ever copied. "
    "Yesterday it printed my 2019 resignation letter, all four pages, "
    "unprompted, and slid it across to my manager."
)


def validate(text: str) -> str:
    """One short joke: single line, 1-280 chars, not only whitespace."""
    clean = text.strip()
    if not clean:
        raise SystemExit("joke is empty")
    if len(clean) > MAX_CHARS:
        raise SystemExit("joke must be 1-280 characters, got %d" % len(clean))
    if "\n" in clean or "\r" in clean:
        raise SystemExit("joke must be a single line")
    return clean


def output_path() -> str:
    """Entry goes to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = validate(JOKE)
    path = output_path()
    # Write directly (no tempfile): the collector runs as another user
    # and must be able to read the file, so it is created mode 0644.
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
