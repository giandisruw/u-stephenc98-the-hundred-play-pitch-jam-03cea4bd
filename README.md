# The Cartographer's Debt

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/giandisruw/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/giandisruw/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A four-line pitch for an original game, built for the make.fun bounty
[The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd).
You owe a map to a dragon, and every map you draw wrong becomes a real place
you must then survive: ink one road, one river, and one lie, then step into
the map to check your work. Every commission is a new impossible geography,
and your lies become permanent landmarks that haunt later maps.

## The pitch

```
The Cartographer's Debt
Hook: You owe a map to a dragon, and every map you draw wrong becomes a real place you must then survive.
Core loop: In the first 30 seconds the dragon drops a half-finished map on your desk, you ink one road, one river, and one lie, and you step into the map to check your work.
Why replay: Every commission is a new impossible geography, your lies become permanent landmarks that haunt later maps, and the dragon's taste grows stranger the more debts you repay.
```

Exactly four lines, 89 words, 488 characters — inside the 120-word / 800-character gate.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes to a different directory
```

No dependencies, no network, no input — `main.py` writes the fixed pitch text
deterministically, so every run produces byte-identical output. Before
writing, it validates the pitch against the 120-word / 800-character /
four-line gate and fails loudly if the gate ever breaks, so a bad pitch
never produces an output file.

## Entry

Built for the make.fun bounty
[u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd).
`main.py` (Python 3) is the entrypoint; the pitch was picked by a local
pairwise tournament over 10 candidate pitches, judged by the Caffeine router
and Bansos Gratis gpt-6.2-astra (see `tournament.jsonl`).

Referral code: `0txwmf1m`
