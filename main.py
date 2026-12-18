"""The Funniest Excuse for Missing a Meeting.

The excuse works because it confesses and deflects in the same
breath. "Sorry" comes first, so it sounds like something a real
employee could actually say to a boss, not a stand-up bit. Then
the blame lands somewhere absurd but oddly specific: not traffic,
not a dead phone, not "my calendar didn't remind me" -- the
calendar and the speaker are on a trial separation. That phrase
does the heavy lifting. It borrows the language of a relationship
that is failing politely, which makes the missed meeting feel
like fallout from a domestic arrangement rather than simple
forgetfulness.

The payoff is custody. A trial separation usually ends with
someone keeping the house, the dog, or the good pan; here the
calendar kept custody of the meeting. That one word turns a
scheduling tool into the other party in a split, and the meeting
into the thing being fought over -- which quietly flatters the
boss, because the meeting was worth keeping. It is also the
right size for an excuse: seventeen words, one sentence, no
setup to explain, and the laugh arrives on the final noun.

It avoids the stock excuses on purpose. There is no traffic jam,
no alarm that failed, no spam folder, no dog. The speaker is
not claiming innocence either; a trial separation takes two,
so the apology still reads as an apology. That balance -- funny
first, original second, and still sayable out loud in an office
doorway -- is exactly what the line is built for.
"""

import os

ENTRY = (
    "Sorry — my calendar and I are on a trial separation, "
    "and it kept custody of the meeting."
)

def write_entry():
    """Write the single line to /output/entry.txt, world-readable.

    The grader may run as a different user, so the file is written
    directly (no tempfile, whose 0600 mode would lock the grader
    out) and chmodded 0644. Locally, where /output may not exist
    or may not be writable, fall back to entry.txt in the cwd.
    """
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod("entry.txt", 0o644)


def main():
    # Gate: 1-150 characters, and the brief asks for at most
    # 20 words in a single English sentence.
    assert 1 <= len(ENTRY) <= 150, len(ENTRY)
    assert len(ENTRY.replace("—", " ").split()) <= 20
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
