"""One-line entry: the funniest excuse for being late to work.

Revision note: the first draft opened with a bare "Snoozed?" fragment,
which buried the benefit. This version leads with the excuse itself —
the alarm snoozed *itself*, shifting blame with a straight face — then
pitches the invented LateProof app that packages that betrayal as
boss-ready evidence: a traffic screenshot for credibility and a guilty
cat for plausible deniability. Core benefit lands in the first sentence,
the features are concrete, and it closes with a download invite, so it
works both as a late-to-work excuse and as an app-store listing.
"""

import os

LINE = (
    "My alarm snoozed itself — LateProof turns that betrayal into a "
    "boss-ready excuse in one tap, with traffic screenshot and guilty "
    "cat. Download free!"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip() and "\n" not in LINE, "line must be one non-blank line"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
