"""One Line: The Moon's Review of Earth entry.

Writes one line, in the Moon's voice reviewing Earth, to
/output/entry.txt, falling back to a local output/ folder when
/output is absent.
"""

import os

LINE = (
    "They paved over the dark so they could work all night, "
    "then paid strangers to teach them how to sleep."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
