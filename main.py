"""One line: the funniest excuse for being late to work.

The joke is a small betrayal by competence itself: the bus finally
behaves, and that is exactly what makes it untrustworthy. It is short
enough to say to a manager with a straight face, which is half the
craft of an excuse.
"""

import os

LINE = (
    "Sorry I'm late — my bus actually arrived on time, "
    "so I assumed it was a trap and waited for the next one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # One breath, one punchline: no wasted words before the trap springs.
    assert len(LINE.split()) <= 24
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
