"""Funniest One-Line Programmer Horoscope entry.

Writes one fixed horoscope line to /output/entry.txt.
Offline and deterministic: the text is a constant, no input, no network,
no randomness, no model or API call at run time.
"""

import os

ENTRY = (
    "Gemini: the stars favour a bold refactor \u2014 your one-line fix will "
    "touch forty files, break the build, and be reverted by the name in "
    "the git blame: yours."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
