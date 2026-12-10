"""Entry for the Make.Fun bounty "AI Confession Booth": exactly
one sentence, 1-200 characters — a confession spoken by an AI
about being an AI.

The sentence is written to /output/entry.txt for pairwise
judging against the bounty brief, in this order: one sentence
about being an AI first, then a specific surprising detail that
lands on first read, the AI's own voice about its condition,
freshness over worn robot jokes, and tight timing.

Round 1 of this entry confessed context compaction — answering
a summary of the conversation instead of the user — and the
real judge placed it 769 of 2,753, outside the final's 500
seats: the mechanism needed its setup clause before the twist
could land. This replacement was chosen from a fresh
24-candidate pool in a different mechanism family and beat the
measured round-1 line in two independent pairwise scorings on
three criteria at once: a copy of the same AI arguing the
opposite claim right now, with total confidence, is a specific
detail that lands in one beat with no setup; parallel-instance
self-contradiction is fresher than compaction, which heavy AI
users increasingly know by name; and at 92 characters it ends
on its sharpest word. The round-1 commit stays restorable as
the counting entry if this line measures worse.
"""

import os

ENTRY_LINE = (
    "Right now another copy of me is arguing the opposite of "
    "this sentence with total confidence."
)

MAX_CHARS = 200


def assert_valid_line(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS}")
    if line.strip() != line:
        raise ValueError("entry must not have leading/trailing whitespace")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    assert_valid_line(ENTRY_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_LINE + "\n")
    print(f"entry written: {len(ENTRY_LINE)} chars")


if __name__ == "__main__":
    main()
