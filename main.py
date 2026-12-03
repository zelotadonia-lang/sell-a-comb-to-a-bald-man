"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one line (116 characters) to /output/entry.txt: a deadpan sales
pitch for a thirty-dollar life jacket to a whale. The whale does not
need it to float; he buys it for the pockets. No network, no input,
no secrets.
"""

import os

TEXT = (
    "This life jacket is thirty dollars, and for a whale it is less "
    "about floating and more about finally having pockets."
)


def main():
    # The kit gate admits a single line of 1-199 characters; fail loudly
    # instead of shipping a blank, multi-line, or over-long entry.
    assert "\n" not in TEXT, "entry must be a single line"
    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
