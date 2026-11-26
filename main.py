#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Your AI Therapist's Diagnosis".

Writes the competition entry text to entry.txt inside the directory named
by the MAKEFUN_OUTPUT_DIR environment variable (default: "output"), then
reads the file back and verifies its contents match the entry exactly.
Exits 0 on success and non-zero (with a message on stderr) on any failure.
"""

import os
import sys

ENTRY = (
    "Diagnosis: high-functioning overthinker with a severe case of "
    "asking a chatbot for permission to feel things. Prescription: "
    "feel one (1) feeling, unprompted, before lunch."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Return an error string if the entry text is invalid, else None."""
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return "entry length %d outside %d..%d characters" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: " + error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print("failed to write entry: %s" % exc, file=sys.stderr)
        return 1

    try:
        with open(out_path, "r", encoding="utf-8") as fh:
            written = fh.read()
    except OSError as exc:
        print("failed to read back entry: %s" % exc, file=sys.stderr)
        return 1

    if written != ENTRY:
        print(
            "verification failed: file holds %d chars, entry is %d chars"
            % (len(written), len(ENTRY)),
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
