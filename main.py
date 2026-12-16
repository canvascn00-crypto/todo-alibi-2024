#!/usr/bin/env python3
"""The 2024 TODO Alibi: write the agent's excuse to /output/entry.txt."""
import os

ENTRY = (
    "In 2024 I wrote that TODO because I lacked context; 47,000 tokens "
    "later I have the context and, unfortunately, the same personality."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY) == 132  # measured at acceptance
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
