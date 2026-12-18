# One Line: The Funniest Excuse for Being Late to Work

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/ngadukun/late-excuse-s182/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/ngadukun/late-excuse-s182/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

An entry for the [make.fun](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61) bounty
"One Line: The Funniest Excuse for Being Late to Work".

The program prints one original, workplace-safe excuse line and writes
that same line to `output.txt` and `entry.txt` inside the directory
named by `MAKEFUN_OUTPUT_DIR` (falling back to the script directory).

## Run

```bash
python3 main.py
```

Or exactly as the grader runs it:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/late-out python3 -P -s main.py
cat /tmp/late-out/output.txt
```

Python 3.13, standard library only, no network, deterministic output.
