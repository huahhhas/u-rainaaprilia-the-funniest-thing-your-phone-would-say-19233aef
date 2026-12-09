#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun bounty entry.

Writes one line, in the phone's own voice, to the output path.
Stdlib only, deterministic, no network.
"""
import os

# Three sentences, one beat each: the fact (1%), the habit ("one more
# episode"), the plea ("let me die"). Keeping them as separate parts
# makes the rhythm visible and lets any single beat be reworded without
# touching the others.
ENTRY_PARTS = [
    "I've been at 1% for an hour.",
    "You keep saying 'one more episode.'",
    "I am begging you to let me die.",
]

ENTRY = " ".join(ENTRY_PARTS)

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
