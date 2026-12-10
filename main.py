"""Letter to a friend after their first crypto mistake.

Writes one short letter (1-700 characters) to /output/entry.txt,
exactly as the contest gate requires. Standard library only.
"""

import os

# Revision notes: open on the 2 a.m. chart-refreshing shame every
# beginner recognises, keep exactly one lesson (size small enough
# that a dip cannot force your hand), no flattery, and close on a
# line the friend can carry into the next trade.
LETTER = (
    "Dear friend,\n\n"
    "I know that sick, quiet feeling after you tap sell: half shame, "
    "half disbelief the money is really gone. I have sat up at 2 a.m. "
    "refreshing a chart, redoing the math as if counting again could "
    "undo it. It cannot, and that is not the end of the story.\n\n"
    "Here is the one thing I wish I had been told: never buy so much "
    "that you need the price to rescue you. If a dip can force your "
    "hand, it was too big before it was ever wrong.\n\n"
    "You are not foolish; you are new, and new is survivable. Put the "
    "phone down tonight. Next time, go small enough to sleep. "
    "Staying calm enough to stay is how people last long enough "
    "to get good, and I believe you will.\n\n"
    "- Your friend, who has been there"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    main()
