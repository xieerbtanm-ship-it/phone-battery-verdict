#!/usr/bin/env python3
"""Write the phone-battery verdict entry line to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Three percent, and you still spent your last charge watching a man "
    "fold fitted sheets instead of texting your sister back."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    # UTF-8 encodability, and reject lone surrogates / control characters
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces between words")


def choose_output_path():
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return primary
    except OSError:
        pass
    fallback = os.path.join(os.getcwd(), "output", "entry.txt")
    os.makedirs(os.path.dirname(fallback), exist_ok=True)
    return fallback


def write_atomically(path, text):
    """Write via a temp file in the same directory, then os.replace."""
    directory = os.path.dirname(path) or "."
    tmp_path = os.path.join(directory, ".entry.txt.tmp")
    data = text.encode("utf-8")
    with open(tmp_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)


def main():
    validate(ENTRY)
    path = choose_output_path()
    write_atomically(path, ENTRY)
    # Byte-exact read-back: catches any added newline or encoding drift.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        print("verification failed: written bytes do not match entry", file=sys.stderr)
        return 1
    if raw.endswith(b"\n"):
        print("verification failed: trailing newline present", file=sys.stderr)
        return 1
    print(f"ok: wrote {len(ENTRY)} chars / {len(ENTRY.split())} words to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
