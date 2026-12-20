"""Write the one-sentence instant-noodle upgrade to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: one sentence of at most 180 characters about
# the single best upgrade to a packet of instant noodles; genuinely
# delicious to imagine, with real tastes, textures and smells; real
# and practical for an ordinary home cook in one or two cheap steps;
# concrete sensory detail, not abstract praise; clear English, no
# wasted words. The upgrade is one spoon of chili crisp -- a jarred
# pantry staple, no cooking -- and the sentence spends its characters
# on what it does to the bowl: crunchy garlic, toasted chiles, glossy
# red oil over salty, springy noodles.
ENTRY = (
    "Spoon one tablespoon of chili crisp over the steaming noodles so "
    "its crunchy garlic, toasted chiles and glossy red oil turn every "
    "salty, springy bite fiery and restaurant-worthy."
)


def main():
    # Gate: UTF-8 text of 1 to 180 characters, not only white space,
    # and the brief asks for exactly one sentence.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() and ENTRY.count(".") == 1 and ENTRY.endswith(".")
    # The single upgrade must stay named, so an accidental edit that
    # drops it fails here before anything is written.
    assert "chili crisp" in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
