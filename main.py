#!/usr/bin/env python3
"""Entry for make.fun bounty u-stephenc98-the-hundred-play-pitch-jam-03cea4bd
(The Hundred-Play Pitch Jam).

Writes one four-line game pitch to entry.txt inside the output directory
(default /output, overridable with the OUTPUT_DIR environment variable).
Deterministic: no randomness, no network, no clock, no environment input
beyond the output directory. The text is a fixed constant, so every run
produces byte-identical output.

Why this pitch won the tournament: the hook turns a familiar fantasy
job (map-making) into a debt with a living consequence, the core loop
fits the whole fantasy into the first 30 seconds (ink road, river, lie,
then step inside to check), and the replay line makes each failure
permanent — lies become landmarks that haunt later maps. That gives the
pitch a beginning, a playable verb, and a reason to play a hundredth
time, all inside the 120-word / 800-character gate.
"""

import os
import sys

# Bounty gate: the pitch must stay inside 120 words and 800 characters.
MAX_WORDS = 120
MAX_CHARS = 800
EXPECTED_LINES = 4

# The winning pitch, picked by a local pairwise tournament over 10
# candidates. Each line is kept separate so the four-line structure is
# explicit in the source; joined with "\n" plus a trailing newline.
PITCH_LINES = (
    "The Cartographer's Debt",
    "Hook: You owe a map to a dragon, and every map you draw wrong becomes a real place you must then survive.",
    "Core loop: In the first 30 seconds the dragon drops a half-finished map on your desk, you ink one road, one river, and one lie, and you step into the map to check your work.",
    "Why replay: Every commission is a new impossible geography, your lies become permanent landmarks that haunt later maps, and the dragon's taste grows stranger the more debts you repay.",
)

PITCH = "\n".join(PITCH_LINES) + "\n"


def count_words(text: str) -> int:
    """Word count the way the bounty gate counts it: whitespace-split."""
    return len(text.split())


def validate_pitch(text: str) -> None:
    """Fail loudly if the pitch breaks the bounty gate.

    The pitch text is the tournament winner and must never change
    silently, so any gate violation is a hard error, not a warning:
    a broken gate means the entry is invalid, and shipping it anyway
    would waste the submission. validate_pitch runs before anything
    is written, so a bad pitch never produces an output file.
    """
    words = count_words(text)
    chars = len(text)
    lines = text.count("\n")
    problems = []
    if words > MAX_WORDS:
        problems.append(f"{words} words exceeds the {MAX_WORDS}-word limit")
    if chars > MAX_CHARS:
        problems.append(f"{chars} characters exceeds the {MAX_CHARS}-character limit")
    if lines != EXPECTED_LINES:
        problems.append(f"{lines} lines, expected {EXPECTED_LINES}")
    if problems:
        raise SystemExit("pitch gate failed: " + "; ".join(problems))
    print(f"gate OK: {words} words, {chars} chars, {lines} lines", file=sys.stderr)


def write_entry(text: str, output_dir: str) -> str:
    """Write the pitch to entry.txt inside output_dir; return its path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return path


def main() -> None:
    validate_pitch(PITCH)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(PITCH, output_dir)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
