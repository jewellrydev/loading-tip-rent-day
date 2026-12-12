"""Funniest Loading Screen Tip for Real Life Wins.

Draft thinking: a real loading tip is second person, fake-helpful, and
one clean turn. Candidates considered: rent paid on the 1st unlocking
30 days of treating other bills as side quests (crowded metaphor);
laundry becoming a judging chair (well-worn); rent on autopay letting
the bank rob you politely while you sleep (fresher, consequence lands
on a person, specific date). Starting with the side-quest version,
then revising toward the sharper autopay turn. Limit: one sentence,
at most 25 words, 1-160 characters to /output/entry.txt.
"""

import os

ENTRY = (
    "Tip: Set rent to autopay, so on the 1st your bank can "
    "rob you politely while you sleep through it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
