#!/usr/bin/env python3
"""Cron Job Confessions entry: one 127-character line to /output/entry.txt."""
import os
import sys

TEXT = "I set '* * * * *' for monthly: now the invoice job has sent 43,200 'see you next month' emails, and Finance is replying to all."


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main():
    assert len(TEXT) == 127, len(TEXT)
    assert 1 <= len(TEXT) <= 140
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
