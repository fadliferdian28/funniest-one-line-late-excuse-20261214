"""Write one single-sentence excuse for being late.

The joke is a held-door trap: one polite gesture turns into a whole
school trip filing past, and the delay is measured in individual
thank-yous. It is a specific, sayable moment rather than a stock
traffic, alarm or dog excuse.
"""

import os

ENTRY = (
    "Sorry, I held the door for one person and 30 schoolchildren "
    "filed through, each thanking me individually."
)


def main() -> None:
    # Deterministic by construction: the same bytes on every run, written
    # straight to the final path with no staging file in the output dir.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
