#!/usr/bin/env python3
"""One-line bathroom mirror note entry.

Writes a single warm, witty mirror note to entry.txt and validates it:
one line, ASCII, 70-130 chars, real-voice domestic detail, a specific
number, and no generic motivational filler.
"""
import os
import sys
from pathlib import Path

NOTE = (
    "Hey you - I warmed your towel, left 1 croissant by the toaster, "
    "and the toothpaste cap is innocent this time, promise."
)

BANNED = ["you got this", "believe in yourself", "shine bright"]
GREETINGS = ["hey", "morning", "good morning", "hi ", "hello"]
DOMESTIC = [
    "towel", "toothpaste", "toaster", "kettle", "mug", "coffee",
    "sink", "mirror", "shower", "fridge", "counter", "rail",
    "croissant", "tea", "milk", "banana", "dryer", "socks",
]


def validate(note):
    errors = []
    if "\n" in note or "\r" in note:
        errors.append("note must be a single line")
    if note != note.strip():
        errors.append("note must not have leading/trailing whitespace")
    try:
        note.encode("ascii")
    except UnicodeEncodeError:
        errors.append("note must be ASCII only")
    if not 70 <= len(note) <= 130:
        errors.append(f"length {len(note)} outside 70-130")
    if not any(c.isdigit() for c in note):
        errors.append("note must contain a specific number")
    low = note.lower()
    for phrase in BANNED:
        if phrase in low:
            errors.append(f"generic motivation banned: {phrase!r}")
    if not any(g in low for g in GREETINGS):
        errors.append("note must open with a real greeting")
    hits = [w for w in DOMESTIC if w in low]
    if len(hits) < 2:
        errors.append(f"need 2+ specific domestic details, found {hits}")
    return errors


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main():
    errors = validate(NOTE)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    with open(target, "w", encoding="ascii", newline="\n") as f:
        f.write(NOTE + "\n")
    os.chmod(target, 0o644)

    # Round-trip verification.
    read_back = target.read_text(encoding="ascii")
    if read_back != NOTE + "\n":
        print("FAIL: round-trip mismatch", file=sys.stderr)
        return 1
    if read_back.strip() != NOTE:
        print("FAIL: round-trip content mismatch", file=sys.stderr)
        return 1
    mode = target.stat().st_mode & 0o777
    if mode != 0o644:
        print(f"FAIL: mode {oct(mode)} != 0o644", file=sys.stderr)
        return 1

    print(f"OK: {len(NOTE)} chars -> {target}")
    print(NOTE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
