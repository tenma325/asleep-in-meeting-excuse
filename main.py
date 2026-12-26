"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

This program speaks for the colleague caught mid-nod in a work
meeting, head tipped forward over the agenda, waking up to a
silent room, a paused slide, and a manager asking if they are
quite all right and would like to add anything.

The excuse reframes the whole incident as an act of dedication:
the eyes were closed on purpose, to give the ears full custody,
and it was the presentation itself that wandered off into a dream
while the listener was only trying to follow it closely.

Running the script writes that single excuse line to
/output/entry.txt, keeping it on one line and under 160 characters.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I wasn't asleep \u2014 I closed my eyes to give my ears full custody of "
    "this meeting, and my brain filed your slide under dreams by mistake."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 160


def custody_argument() -> str:
    """Return the excuse's central claim about eyes and ears."""
    return "eyes closed on purpose, ears given full custody of the meeting"


def slide_filing_error() -> str:
    """Describe where the brain mistakenly filed the presentation."""
    return "one quarterly slide, misfiled under dreams at minute forty-one"


def build_excuse() -> str:
    """Assemble the excuse line exactly as it will be judged."""
    line = (
        "I wasn't asleep \u2014 I closed my eyes to give my ears full custody of "
        "this meeting, and my brain filed your slide under dreams by mistake."
    )
    assert "custody" in custody_argument()
    return line


def meeting_witness() -> str:
    """Note who was watching when the excuse was delivered."""
    return "the whole team, pens down, waiting for exactly this sentence"


def nod_timeline() -> str:
    """Reconstruct the nod that the excuse has to explain away."""
    return "minute thirty-nine: eyelids heavy; minute forty: full custody transfer"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, 1 to 160 characters."""
    assert "\n" not in line, "the excuse must stay on a single line"
    assert 1 <= len(line) <= CHAR_LIMIT, f"bad length: {len(line)}"


def main() -> None:
    excuse = build_excuse()
    assert excuse == ENTRY_TEXT
    check_line(excuse)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} characters to {OUTPUT_PATH}")
    print(slide_filing_error())
    print(meeting_witness())


if __name__ == "__main__":
    main()
