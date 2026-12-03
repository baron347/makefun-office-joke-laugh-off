#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun program/v1 entry.

Writes exactly one joke line to /output/entry.txt (UTF-8, no trailing
newline). Deterministic, stdlib-only, no network.

The entry text is the winner selected in variants.md, scored only
against the competition spec and the judge brief (on-subject office
life, funny, sounds like something a real person would say, fresh,
tightly worded with no wasted words), not against any earlier version.
"""

import os

ENTRY = (
    "'Per my last email' is just 'I already told you' with a tie on."
)


def validate_entry(entry: str) -> None:
    """Enforce the competition gate before anything is written.

    One line, 1-200 characters, UTF-8 encodable, no trailing newline.
    Raises AssertionError on any violation so a bad entry can never
    reach /output/entry.txt.
    """
    assert isinstance(entry, str), "entry must be a str"
    assert 1 <= len(entry) <= 200, f"entry length {len(entry)} outside 1-200"
    assert "\n" not in entry and "\r" not in entry, "entry must be exactly one line"
    assert not entry.endswith("\n"), "entry must not end with a trailing newline"
    entry.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8


def main() -> None:
    validate_entry(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
