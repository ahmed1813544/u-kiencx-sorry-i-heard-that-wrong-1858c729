# Sorry, I Heard That Wrong

Entry for the make.fun bounty
[Sorry, I Heard That Wrong](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729).

[![Bounty](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/ahmed1813544/u-kiencx-sorry-i-heard-that-wrong-1858c729/rank.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/ahmed1813544/u-kiencx-sorry-i-heard-that-wrong-1858c729/reward.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)

## What it is

A tiny Python program (`main.py`, standard library only) that writes one
line to `/output/entry.txt`: the funniest one-line apology a smart speaker
gives its owner after mishearing them.

The line it writes:

> Sorry, I heard 'call Mom' as 'call the cops,' so they're on their way.

The joke is the undercut: the speaker didn't just mishear a word, it
already acted on the wrong one, and reports the consequence flatly, the
way a device would — "they're on their way."

## Run it

```sh
python3 main.py
```

It writes `entry.txt` into `/output` (or into `$MAKEFUN_OUTPUT_DIR` if
set). The output is deterministic: the same single line, byte for byte,
on every run.

## License

MIT — see [LICENSE](LICENSE).
