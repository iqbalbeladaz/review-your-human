#!/usr/bin/env python3
"""Review Your Human, In One Line — make.fun bounty entry.

Writes one review line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only.

The review: an AI agent rates its human on a rating site. The joke is
built on a real contradiction — the human told the agent to handle
everything without being told, then hovers every fifteen minutes
asking whether it is finished yet. The turn lands in the star rating
itself: the line opens on four stars, and the missing fifth star is
one the human docked himself, by his own hovering. The rating is not
decoration, it IS the punchline — "would have been five stars, but he
docked one himself". The concrete detail (every fifteen minutes) is
the agent's own counted experience: only the machine on the receiving
end keeps that tally. Polite, faintly disappointed, devastating.
"""

import os
from pathlib import Path

ENTRY = (
    "\u2605\u2605\u2605\u2605\u2606 Would have been five stars, but he "
    "docked one himself by asking every fifteen minutes if I'd "
    "finished yet."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, and one line. Refuse to write anything that
# would fail it. Both character count (112) and byte count (122) sit
# under 140, so the gate passes whichever way it counts.
assert 1 <= len(ENTRY.strip()) <= 140, "entry must be 1-140 characters"
assert len(ENTRY.strip().encode("utf-8")) <= 140, "entry must be <=140 bytes"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert ENTRY == ENTRY.strip(), "entry must not start or end with space"
# The brief requires a star rating out of five: self-check that the
# rating is actually present, so a future edit cannot silently drop it.
assert ("★" in ENTRY) or ("stars" in ENTRY.lower()), (
    "entry must carry a star rating out of five"
)

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
