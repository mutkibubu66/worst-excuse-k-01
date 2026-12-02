#!/usr/bin/env python3
"""The worst excuse for replying "k" to a three-paragraph message.

A tiny deterministic composition engine: it assembles the excuse from
themed word banks -- a long-suffering opener, a shamelessly bad excuse,
and a dismissive kicker -- and prints exactly one line.

The joke: the sender did the full work (read all three paragraphs,
twice, took notes, felt feelings) and then answered with a single
letter anyway, blaming a thumb-union strike. Maximum effort in,
minimum effort out, zero remorse.
"""

import sys

# Fixed seed: the same line is produced on every run, on any machine.
SEED = 20261203

# --- Word banks -----------------------------------------------------------

OPENERS = [
    "I read all three paragraphs twice, took notes, and replied 'k'",
    "I printed your message, highlighted the key points, and replied 'k'",
    "After careful study of your essay, I replied 'k'",
]

EXCUSES = [
    "because my thumbs went on strike after paragraph two",
    "because my keyboard only had one letter left in it",
    "because paragraph three unionised my thumbs",
    "because my phone charges by the letter and I'm on a budget",
]

KICKERS = [
    "and the union only allows one letter per essay.",
    "so take the 'k' and be grateful it wasn't an emoji.",
    "and 'k' was the abridged version.",
    "and I've already moved on to ignoring your next message too.",
]


def pick(bank, salt):
    """Deterministically pick one item from a bank.

    Plain modular arithmetic on a fixed seed: no RNG state, so the
    result is identical on every Python version and every run.
    """
    return bank[(SEED * 31 + salt) % len(bank)]


def build_line():
    """Assemble the excuse from the three banks."""
    opener = pick(OPENERS, 7)
    excuse = pick(EXCUSES, 13)
    kicker = pick(KICKERS, 29)
    return f"{opener} {excuse} {kicker}"


def main():
    line = build_line()

    # Self-checks: the entry must be exactly one line, inside the
    # 1-200 char window, and short enough to be a single breath of
    # shamelessness. A failure here is a loud exit, not a bad print.
    if "\n" in line or "\r" in line:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if not line.strip() or line != line.strip():
        print("FAIL: entry must not be blank or padded", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"FAIL: entry is {len(line)} chars, must be 1-200", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
