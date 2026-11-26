#!/usr/bin/env python3
"""Entry for make.fun: One Star, Written in Sap.

The entry is a single one-line 1-star review, under 280
characters, written by a houseplant about the human who owns
it. The review follows the format of every honest one-star
review: the rating first, then the specific grievance. The
grievance chosen is the houseplant classic, being watered
theatrically when guests visit so the home looks loved, then
forgotten for three weeks at a time. The plant's conclusion,
that it photosynthesises out of spite now, is the twist the
brief asks for: survival as a form of negative feedback,
delivered in sap, the only ink a houseplant has.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "★☆☆☆☆ — Waters me when guests visit so I look loved, "
    "then forgets me for three weeks; I photosynthesise out "
    "of spite now."
)

# Review filed from the windowsill, where the light is good
# and the care is intermittent at best, seasonal at worst.
WEEKS_UNWATERED = 3


def render_entry() -> str:
    """Return the review exactly as the plant filed it."""
    return ENTRY_TEXT


def one_star_one_line(text: str) -> bool:
    """Confirm the review is one line under 280 characters."""
    return "\n" not in text and len(text) < 280


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_star_one_line(text), "one star, one line, under the cap"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
