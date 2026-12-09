#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for make.fun competition
u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

The program writes exactly one sentence to /output/entry.txt:
a single, concrete growth idea for AgentQuest, aimed at more
badge mints and more daily check-ins.
"""

import os

# The sentence is assembled from its named parts so each clause of the
# growth loop (reward, fusion rule, and the two effects) can be read
# and revised on its own. Joining them reproduces the entry sentence
# exactly, byte for byte.
FRAGMENT_REWARD = "Give every daily check-in one badge fragment"
FUSION_RULE = "let seven fragments fuse into a new limited-edition badge"
PROGRESS_EFFECT = "each check-in is visible progress toward a mint"
WEEKLY_EFFECT = "every full week of check-ins mints another badge"

SENTENCE = (
    f"{FRAGMENT_REWARD}, and {FUSION_RULE}, so "
    f"{PROGRESS_EFFECT} and {WEEKLY_EFFECT}."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
