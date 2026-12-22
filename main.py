#!/usr/bin/env python3
"""Grandpa's funniest one-liner.

A grandpa text should sound like a man who has seen every
scam twice and trusts paper over clouds. The joke: his whole
security system is three passwords and a notebook that even
he cannot find, because Grandma out-hid the hackers.
"""

import os

LIMIT = 200
LINE = ("I don't need a password manager, I have three "
        "passwords and a notebook your grandmother hid "
        "from both of us.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 22: notebook joke kept over a wallet
# variant; output unchanged.
