# worst-excuse-k-01

[![worst-excuse-k-01](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![Rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/mutkibubu66/worst-excuse-k-01/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![Reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/mutkibubu66/worst-excuse-k-01/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

A tiny entry for the make.fun competition ["The Worst Excuse for Replying k to a Three-Paragraph Message"](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707). The program deterministically composes and prints one original, shamelessly bad excuse for answering a three-paragraph message with a single letter "k".

## The line

> I printed your message, highlighted the key points, slept on it, and replied 'k' because paragraph three unionised my thumbs and honestly, 'k' was the abridged version.

## How it works

`main.py` is a small composition engine built only on the Python standard library. It assembles the excuse from three themed word banks — a long-suffering opener, a shameless excuse, and a dismissive kicker — picked deterministically from a fixed seed, so every run prints the same line. Before printing, it checks its own work: the line must be a single line, non-empty, and at most 200 characters. If any check fails, it exits with an error instead of printing a bad entry.

## Run it

```sh
python3 main.py
```

That is all it needs: only the Python standard library, no extra packages, no network, no files outside this repo.

## Links

- Bounty: https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707
- Referral code: `ct1m5zev`
