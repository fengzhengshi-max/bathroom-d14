#!/usr/bin/env python3
"""Funniest one-line bathroom-mirror note for a morning discovery.

Candidates considered:
1. "Morning! The toothpaste cap is judging you, but I'm rooting for you."
2. "You survived the alarm clock; the rest of today is just bonus rounds."
3. "Reminder: you're loved, you're capable, and there's coffee."
4. "Whoever keeps finishing the hot water: I forgive you. Mostly."
5. "Hey sleepyhead — future you says thanks for brushing your teeth."
6. "You beat the alarm clock, so today is winnable — coffee's on, bedhead and all."

Why the final line won: it is anchored in two concrete morning details
(the alarm clock and bedhead/coffee), it encourages rather than merely
teases, and it sounds like something a partner or housemate would actually
scribble on a sticky note before leaving the bathroom. The warmth carries
the joke instead of snark doing all the work.
"""

import os

LINE = (
    "Morning, sleepyhead: you beat the alarm clock, so today is already "
    "winnable — coffee's on, bedhead and all, you've got this."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
