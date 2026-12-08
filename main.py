#!/usr/bin/env python3
"""Entry for make.fun bounty "One Sentence to Grow AgentQuest".

Writes one sentence to /output/entry.txt: a single growth idea for
AgentQuest aimed at more badge mints and more daily check-ins.

The idea: turn the daily check-in itself into a mint. Each check-in
mints one piece of that week's badge, a piece missed that day expires
for good, and only a full week of check-ins completes the set. Every
check-in is therefore literally a mint, every finished set is one
more badge on the player's profile, and the piece about to expire
gives players a concrete reason to come back tomorrow instead of
drifting away.
"""

import os

SENTENCE = (
    "Mint one piece of the weekly badge at each daily check-in, and "
    "let a missed day's piece expire for good, so players come back "
    "daily to finish the set — every check-in a mint, every finished "
    "set a new badge on their profile."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
