"""Your Fridge's Funniest One-Line Complaint About You.

Writes exactly one line of text (1-280 characters) to entry.txt in the
output directory, and prints the same line.
"""

import os

# One line, under 160 characters: specific beats generic every time.
ENTRY = "I'm not a fridge, I'm witness protection for leftovers you swear you'll eat tomorrow — that sauce expired during a previous administration."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    elif os.path.isdir("/output"):
        output_dir = "/output"
    if output_dir:
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
