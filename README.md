# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/Joppy26/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/Joppy26/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

A tiny deterministic Python program that delivers one original line in the umbrella's own voice: its excuse for vanishing the moment the rain started, with a sharp twist about how it is treated the rest of the time.

## Run

```sh
python3 main.py
```

This writes the one-line entry to `/output/entry.txt`, creating the parent directory if needed.

To write somewhere else, pass a path as the first argument:

```sh
python3 main.py /tmp/entry.txt
```

Or set the `ENTRY_OUTPUT` environment variable:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```
