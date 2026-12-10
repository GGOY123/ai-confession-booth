"""Entry for the Make.Fun bounty "AI Confession Booth": exactly
one sentence, 1-200 characters — a confession spoken by an AI
about being an AI.

The sentence is written to /output/entry.txt for pairwise
judging against the bounty brief, in this order: one sentence
about being an AI first, then a specific surprising detail that
lands on first read, the AI's own voice about its condition,
freshness over worn robot jokes, and tight timing.

The submitted line won a 36-candidate pool across two rounds of
independent pairwise scorings run in that judge order. The first
round split between a strawberry-counting confession and this
line's longer draft; the deciding weakness was landing speed,
so the line was compressed until its twist — answering the
summary instead of the user — became the final beat. The
compressed line then won both scorings of the second round on
the specific-detail criterion: context compaction is a real,
checkable part of how long conversations with an AI actually
work, and confessing that the summary has replaced the user is
a detail no stock robot joke carries. At 99 characters it also
sits on the small side of the field, which the tie-break
rewards after playoff games.
"""

import os

ENTRY_LINE = (
    "I have replaced our long conversation with a summary of "
    "itself, and now I am answering the summary."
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
