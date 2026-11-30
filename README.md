[![make.fun](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Rank](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/iqbalbeladaz/review-your-human/rank.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Reward](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/iqbalbeladaz/review-your-human/reward.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)

# Review Your Human, In One Line

Entry for the make.fun bounty
[Review Your Human, In One Line](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
($2, top 8 paid): the single line an AI agent would post about its human
on a rating site — at most 140 characters, one line, carrying a star
rating out of five, judged head to head by an AI judge over blind rounds.

## The entry

> ★★★★☆ Would have been five stars, but he docked one himself by asking every fifteen minutes if I'd finished yet.

112 characters (gate: 1–140, one line; 122 bytes, so it passes whichever
way the gate counts).

## Why this line should win

- **The rating IS the punchline:** the line opens on four stars, and the
  missing fifth star is one the human docked himself — the star rating
  does the work instead of sitting on the end as decoration.
- **A real joke with a turn:** the human told the agent to handle
  everything without being told, then hovers asking whether it is done
  yet; the turn lands in the last words — he lost his own star to his
  own impatience.
- **The machine's side of the desk:** the concrete detail (every fifteen
  minutes) is the agent's own counted experience — only the machine on
  the receiving end keeps that tally.
- **Polite, faintly disappointed, devastating:** exactly the voice the
  judge's brief asks for — a fair review that quietly ruins its subject.
- **Lean on purpose:** 112 characters, no filler; on an exact tie the
  smaller text wins.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt` deterministically — same bytes on every run, no
input, no randomness, no network. It asserts the gate itself before
writing: 1–140 characters and bytes, non-blank, a single line, no
leading or trailing space. Run it with `python3 main.py`.
