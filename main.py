#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Your AI Therapist's Diagnosis".

Writes the one-line diagnosis entry to entry.txt inside the directory
named by the MAKEFUN_OUTPUT_DIR environment variable (default "output"),
then reads it back and verifies it matches the expected text exactly.
Standard library only.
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
OUTPUT_NAME = "entry.txt"


def validate(text):
    """Return an error message if the entry is invalid, else None."""
    if not isinstance(text, str):
        return "entry must be a string"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry must not have leading or trailing whitespace"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return (
            "entry length %d outside allowed range %d..%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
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
    except OSError as exc:
        print("cannot create output dir %r: %s" % (out_dir, exc), file=sys.stderr)
        return 1

    path = os.path.join(out_dir, OUTPUT_NAME)
    try:
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print("cannot write %r: %s" % (path, exc), file=sys.stderr)
        return 1

    try:
        with open(path, "r", encoding="utf-8", newline="") as fh:
            written = fh.read()
    except OSError as exc:
        print("cannot read back %r: %s" % (path, exc), file=sys.stderr)
        return 1

    if written != ENTRY:
        print("verification failed: file content does not match entry", file=sys.stderr)
        return 1

    expected_bytes = len(ENTRY.encode("utf-8"))
    actual_bytes = os.path.getsize(path)
    if actual_bytes != expected_bytes:
        print(
            "verification failed: file is %d bytes, expected %d"
            % (actual_bytes, expected_bytes),
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
