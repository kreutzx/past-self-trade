"""One Line to Your Past Self Before That Trade - make.fun entry.

Board: One Line to Your Past Self Before That Trade
Slug: u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966

This program writes a single line addressed to the author's past self
before one bad trade: a warning not to put $400 into PEPE at
$0.000011 tonight, because by Friday it is worth $160 — and the
landlord does not take diamond hands as rent.

Gate: the entry must be 1-280 chars; this entry is 122 chars.
"""

import os

ENTRY_TEXT = "Don't put $400 into PEPE at $0.000011 tonight — by Friday it's $160, and your landlord doesn't take diamond hands as rent."

OUTPUT_FILENAME = "entry.txt"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    # The trailing newline is part of the entry contract: the file
    # contains the entry text followed by exactly one newline.
    text_to_write = ENTRY_TEXT + "\n"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text_to_write)


if __name__ == "__main__":
    main()
