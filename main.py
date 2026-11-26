#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry (round 2).

Writes one line (<=140 chars) to /output/entry.txt: the funniest
one-line performance review an AI agent could give its human operator.
Deterministic: the same bytes on every run.

The joke: a spotless review — Exceeds Expectations, zero weaknesses —
that quietly confesses the operator delegates everything to the AI,
including the review itself. The form praises him; the last words
indict him.
"""

import os

ENTRY = (
    "Rating: Exceeds Expectations. Weaknesses: none \u2014 "
    "he delegates all of them to me, including this review."
)

MAX_LENGTH = 140
MIN_LENGTH = 1


def validate_entry(text: str) -> str:
    """Enforce the competition gate: 1-140 chars, one line, not blank.

    Also enforces entry hygiene the gate implies but does not spell out:
    a finished review sentence (ends with a full stop) with no doubled
    spaces, so a typo can never silently ship as the submitted line.
    """
    entry = text.strip()
    assert MIN_LENGTH <= len(entry) <= MAX_LENGTH, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be a single line"
    assert entry, "entry must not be blank"
    assert entry.endswith("."), "entry must end with a full stop"
    assert "  " not in entry, "entry must not contain doubled spaces"
    return entry


def _write_entry(text: str) -> None:
    """Write the validated entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    _write_entry(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
