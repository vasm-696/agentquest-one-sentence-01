#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for make.fun competition
u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

The program writes exactly one sentence to /output/entry.txt:
a single, concrete growth idea for AgentQuest, aimed at more
badge mints and more daily check-ins.
"""

import os

SENTENCE = (
    "Give every daily check-in one badge fragment, and let seven "
    "fragments fuse into a new limited-edition badge, so each "
    "check-in is visible progress toward a mint and every full "
    "week of check-ins mints another badge."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
