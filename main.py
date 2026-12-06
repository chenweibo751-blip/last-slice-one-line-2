#!/usr/bin/env python3
"""Write the Last Slice, One Line entry to /output/entry.txt.

The entry is one line, 117 characters, spoken by the last slice of pizza
left in the box that nobody took. Deterministic: no network, no randomness,
no clock. The output directory comes from MAKEFUN_OUTPUT_DIR, falling back
to /output. Nothing here touches /output itself: only the entry.txt file
inside it is created.
"""
import hashlib
import os

ENTRY = "They all took a slice and left me the box, the grease stain, and a front-row seat to the fridge light flickering out."


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-140")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    expected = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != expected:
        raise SystemExit("entry.txt does not match the entry after write")
    print(f"wrote {path} ({len(ENTRY)} chars, sha256 {digest[:12]}...)")


if __name__ == "__main__":
    main()
