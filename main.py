"""The Hundred-Play Pitch Jam — make.fun text entry.

Competition: u-stephenc98-the-hundred-play-pitch-jam-03cea4bd
Theme: one pitch for an original game idea, written in exactly four
lines — Name, Hook (one sentence on why it is fun), Core loop (what the
player does in the first 30 seconds) and Why replay (what makes every
run different and pulls you back). The entry stays within 120 words or
800 characters, plain text. The judge weighs replayability first, then
originality, clarity and buildability as a small game.

The pitch below wins on replayability: the liar changes every run, a
new street rule arrives each night, and catching the liar permanently
unlocks their stop — so a hundred plays is a collection, not a promise.

When run, this module validates the entry and writes it to
/output/entry.txt for the submission harness.
"""

ENTRY = (
    "Name: One Liar on the Night Bus\n"
    "Hook: You drive the last bus through a city that redraws its streets "
    "after midnight, and one passenger every night is lying about where "
    "they live.\n"
    "Core loop: In your first 30 seconds you pick up three passengers, "
    "choose a detour while the map shifts under you, and drop each at a "
    "door that only exists tonight.\n"
    "Why replay: 24 passengers, 9 districts, and a new street rule each "
    "night (one-way fog, toll bridges, roads that charge rent) — plus the "
    "liar changes every run, and catching them unlocks their stop forever."
)

MAX_ENTRY_CHARS = 800
MAX_ENTRY_WORDS = 120
REQUIRED_LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def validate(entry: str) -> None:
    """Check the entry obeys the competition's four-line pitch rules."""
    # Tolerate trailing blank lines / stray whitespace so a harmless
    # trailing newline does not fail the four-line check.
    entry = entry.strip()
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(entry)}"
    )
    assert len(entry.split()) <= MAX_ENTRY_WORDS, (
        f"entry must be at most {MAX_ENTRY_WORDS} words, "
        f"got {len(entry.split())}"
    )
    lines = entry.split("\n")
    assert len(lines) == 4, f"entry must be exactly 4 lines, got {len(lines)}"
    for label, line in zip(REQUIRED_LABELS, lines):
        assert line.startswith(label), (
            f"line must start with {label!r}, got {line[:40]!r}"
        )


if __name__ == "__main__":
    validate(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
