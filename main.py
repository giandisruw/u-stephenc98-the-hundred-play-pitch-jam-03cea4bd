#!/usr/bin/env python3
"""Entry for make.fun bounty u-stephenc98-the-hundred-play-pitch-jam-03cea4bd
(The Hundred-Play Pitch Jam).

Writes one four-line game pitch to /output/entry.txt. Deterministic:
no randomness, no network, no clock, no environment input. The text is
a fixed constant, so every run produces byte-identical output.
"""

PITCH = (
    "The Cartographer's Debt\n"
    "Hook: You owe a map to a dragon, and every map you draw wrong becomes a real place you must then survive.\n"
    "Core loop: In the first 30 seconds the dragon drops a half-finished map on your desk, you ink one road, one river, and one lie, and you step into the map to check your work.\n"
    "Why replay: Every commission is a new impossible geography, your lies become permanent landmarks that haunt later maps, and the dragon's taste grows stranger the more debts you repay.\n"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
