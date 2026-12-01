#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes a single line — the funniest excuse for skipping the gym
today — to /output/entry.txt.

The line: a real, specific detail (the Fitbit praising a walk to the
fridge) does the work, and the payoff lands on the last few words:
the speaker is protecting a peak-performance schedule that consists
entirely of not going. It sounds like something a real person would
actually say to get out of a workout.

Verified locally: the line is 131 characters (gate allows 1–200),
written with no trailing newline so the file holds exactly the line.
"""

import os

LINE = (
    "Skipping the gym today \u2014 my Fitbit just congratulated me for "
    "walking to the fridge, and I don't want to peak too early in the week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
