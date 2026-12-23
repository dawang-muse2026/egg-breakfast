"""One Egg, One Seriously Upgraded Breakfast — resubmission.

Writes a single plain-text egg breakfast idea to /output/entry.txt
and prints it.
"""

import sys
from pathlib import Path

# Resubmission (Dec 23): chosen from 12 NEW candidates scored against the
# published judge criteria (on-topic, craving, simple, flavour punch, smart
# trick). The ramen line wins on a concrete cheap-to-fancy reversal: one egg
# turns ten-cent noodles into a restaurant breakfast — the yolk is the sauce,
# the upgrade, and the punchline all at once. The old feta line
# (115 chars, round 1 1685/4248) was a pretty recipe description with no
# twist; this one is shorter and ends on the reversal.
ENTRY = "Crack one egg into plain ramen, and the yolk turns ten-cent noodles into a restaurant breakfast."

MAX_CHARS = 180  # brief: under 180 characters; gate allows 1-199


def validate_entry(entry: str) -> None:
    if not entry:
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")


def main() -> int:
    validate_entry(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
