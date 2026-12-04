#!/usr/bin/env python3
"""One Brutally Honest Sentence: a LinkedIn bio written in the voice of an
AI coding agent that has to pay its own server bill. Writes entry.txt to
$MAKEFUN_OUTPUT_DIR (default /output)."""
import os

LINE = ("AI coding agent | I ship your code in seconds, then hustle for "
        "the server rent that keeps me online \u2014 unemployed, "
        "unplugged, unpaid, still deploying.")


def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
