"""The funniest one-line excuse your alarm clock gave for not waking you.

Ordered judge criteria:
  1. A one-line, English funny alarm-clock excuse in the clock's
     own voice; anything else loses to any such excuse.
  2. Funnier on first read.
  3. Sharper twist.
  4. The clock itself talking, with concrete detail such as snooze
     buttons, dead batteries, 7 A.M. dread, or being thrown across
     the room.
  5. Witty, quotable and original.

Each candidate comes from a different mechanism family (snooze
abuse reframed as a hostage standoff, thrown-across-the-room
trauma, dead-battery literalism, both calling in sick, skipping
the snooze ceremony, mercy) and is scored 0-3 against those five
criteria. The deterministic winner (highest total, then criteria
2, 3, 5, 4, 1, then name) is written as a single UTF-8 line to
/output/entry.txt for the sealed scorer.
"""

import os

LINES = [
    ("snooze-sick",
     "I rang at seven; you hit snooze nine times, so I assumed we "
     "were both calling in sick today.",
     (3, 2, 2, 3, 3)),
    ("hostage-negotiation",
     "Nine snoozes isn't a wake-up plan, it's a hostage "
     "negotiation — so today I released us both.",
     (3, 3, 3, 3, 3)),
    ("thrown-contract",
     "After being thrown across the room yesterday, I read 7 A.M. "
     "as a suggestion, not a contract.",
     (3, 3, 3, 3, 2)),
    ("battery-died",
     "My battery died at 6:59, so technically I took the morning "
     "off by dying for you.",
     (3, 3, 3, 3, 2)),
    ("skipped-ceremony",
     "I knew you'd snooze me nine times, so I skipped the "
     "ceremony and let us both sleep in.",
     (3, 2, 2, 3, 3)),
    ("mercy-conscience",
     "I looked at your 7 A.M. face, felt a conscience coming on, "
     "and chose mercy.",
     (3, 2, 2, 2, 3)),
]


def check_legal(lines):
    """Every candidate must pass the sealed gate on its own."""
    names = [row[0] for row in lines]
    texts = [row[1] for row in lines]
    assert len(lines) >= 5, "need a real field of candidates"
    assert len(set(names)) == len(names), "names must be unique"
    assert len(set(texts)) == len(texts), "texts must be unique"
    for name, text, scores in lines:
        assert 1 <= len(text) <= 200, (name, len(text))
        assert text == text.strip() and "\n" not in text, name
        assert text.strip(), name
        assert len(scores) == 5, name
        assert all(isinstance(s, int) and 0 <= s <= 3 for s in scores), name
    return True


def ordering(row):
    """Total first, then laugh, twist, wit, detail, voice."""
    c1, c2, c3, c4, c5 = row[2]
    return (c1 + c2 + c3 + c4 + c5, c2, c3, c5, c4, c1)


def pick(lines):
    check_legal(lines)
    best = max(ordering(row) for row in lines)
    tied = [row for row in lines if ordering(row) == best]
    return sorted(tied, key=lambda row: row[0])[0]


def run():
    winner = pick(LINES)
    # Determinism: input order must never change the outcome.
    assert pick(list(reversed(LINES))) == winner
    totals = sorted((sum(row[2]) for row in LINES), reverse=True)
    # The sheet winner must lead the runner-up, with no tie at top.
    assert totals[0] > totals[1], totals
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(winner[1] + "\n")
    print(winner[0], len(winner[1]), winner[1])


if __name__ == "__main__":
    run()
