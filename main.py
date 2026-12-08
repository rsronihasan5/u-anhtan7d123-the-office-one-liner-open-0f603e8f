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


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
