"""ETH Tomorrow: sharpest one-liner price call.

Writes the single call text to /output/entry.txt.
"""

import os

ENTRY = "ETH grinds lower toward $1,380 as the broad crypto sell-off continues; invalidated if ETH reclaims $1,470."

# The call must stay one to two sentences, at most 240 characters,
# with a direction, one catalyst, and one exact invalidation level.
assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
