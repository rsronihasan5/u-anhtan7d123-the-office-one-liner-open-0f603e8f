"""The Office One-Liner Open — writes one office joke to /output/entry.txt.

Python standard library only.
"""

import os

JOKE = (
    "Our boss printed the quarterly goals on a poster, hung it crooked, "
    "and left for a conference, and six months later the only goal anyone "
    "in this office still remembers is straightening that poster, which "
    "nobody has done because it is not in anyone's job description."
)


OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    # The bounty gate is 1-280 non-whitespace characters: fail loudly
    # instead of writing an entry the judge would never see.
    if not (1 <= len(JOKE) <= 280 and JOKE.strip()):
        raise SystemExit("entry outside the 1-280 character gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
