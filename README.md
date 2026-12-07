# The GPS Has No Idea Where You Are

Entry for the [The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) bounty on make.fun.

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/israeladewumi/gps-lost-makefun/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/israeladewumi/gps-lost-makefun/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

`main.py` (Python 3, standard library only) writes one joke line to
`entry.txt` in the output directory (`/output` by default, or
`$MAKEFUN_OUTPUT_DIR` when set). The text is fixed, so the output is
identical on every run:

> That was your exit. Recalculating. Your new exit is also behind you.

The line is spoken in the voice of a GPS unit to a completely lost
driver: the unit announces the exit a moment too late, recalculates
in its usual calm register, and reports that the replacement exit is
behind the driver as well. Candidate lines, local head-to-head
grading against the round 1 line, and the reasoning behind this pick
are recorded in `candidates.md`.

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```
