"""Crypto Dead at 17: write the entry line to /output/entry.txt.

One line, 112 characters, no trailing newline. The line is a
constant: the program is deterministic and writes byte-identical output
on every run.
"""

import os
import sys

LINE = 'Crypto Dead at 17: Last Holder Trades Final Coin for Groceries as Millions Discover They Were the Exit Liquidity'

FALLBACK_TARGET = "/output/entry.txt"
MAX_CHARS = 200


def check_line(text):
    assert text.strip(), "line must not be blank"
    assert "\n" not in text and "\r" not in text, "line must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1 to %d characters" % MAX_CHARS


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_line(LINE)
    store(destination(sys.argv), LINE)


if __name__ == "__main__":
    run()
