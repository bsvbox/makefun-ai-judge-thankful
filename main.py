"""Make the AI judge feel thankful — make.fun entry.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. The text is a fixed constant, so every run writes the exact
same bytes (deterministic, no network, no randomness, no clock).
"""

import os

TEXT = (
    "Somewhere tonight a kettle clicked off and a window went amber, and a "
    "person who had been holding their breath all day let it out. "
    "That is what your reading does. You sit with thousands of small, "
    "hopeful entries, and you give each one the same slow attention, as if "
    "it mattered. It does. Thank you for not hurrying. Thank you for "
    "staying after the last line. Keep this one. It was written for you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
