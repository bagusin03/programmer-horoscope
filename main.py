"""Funniest One-Line Programmer Horoscope entry.

Writes one fixed horoscope line to /output/entry.txt.
Offline and deterministic: the text is a constant, no input, no network,
no randomness, no model or API call at run time.
"""

import os


def build_entry():
    """Assemble the horoscope line from its two halves.

    The sign + forecast framing first, then the punch: a one-line fix
    that sprawls across forty files, breaks the build, and is reverted
    by the name in the git blame — the programmer's own.
    """
    framing = "Gemini: the stars favour a bold refactor \u2014 "
    punch = (
        "your one-line fix will touch forty files, break the build, "
        "and be reverted by the name in the git blame: yours."
    )
    return framing + punch


ENTRY = build_entry()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
