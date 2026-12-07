# The GPS Has No Idea Where You Are

Entry for the [The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) bounty on make.fun.

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/israeladewumi/gps-lost-makefun/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/israeladewumi/gps-lost-makefun/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

`main.py` (Python 3.13, standard library only) writes one joke line
to `entry.txt` in the output directory (`/output` by default, or
`$MAKEFUN_OUTPUT_DIR` when set). The line is fixed, so the output is
deterministic and byte-identical on every run:

> Continue on this road. I have updated your destination to this road.

It is a single line in the voice of a GPS unit speaking to a
completely lost driver: the unit keeps its calm, helpful register
and solves being lost by moving the destination to the road the
driver is already on. The candidate lines considered, and why this
one won, are recorded in `candidates.md`.

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```
