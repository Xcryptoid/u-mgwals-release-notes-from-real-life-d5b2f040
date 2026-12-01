"""Entrypoint: write one release note from real life to /output/entry.txt.

Stdlib only. The entry is a fixed text composed for this competition; the
program enforces the 1-160 character gate before writing.
"""

import os

ENTRY = (
    "v2.4.1 \u2014 Snooze capped at 9 presses. "
    "The 6:00 alarm now clocks in at 6:47 and blames the traffic."
)

# Angle: the alarm is a late employee. Version number and bug-style caps
# keep it reading as a real release note; the numbers (9 presses, 6:00,
# 6:47) are the concrete habit details, and the excuse lands last.
# No control characters are allowed in the entry: a stray tab or newline
# would break the single-line changelog format, so reject them outright.


def main():
    text = ENTRY
    if any(ord(c) < 32 for c in text):
        raise SystemExit("entry contains a control character")
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry is {len(text)} characters; gate is 1-160")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
