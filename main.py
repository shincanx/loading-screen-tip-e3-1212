"""Loading screen tip for real life (entry 3).

Writes one tip, at most 25 words, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

TIP = (
    "Tip: Photograph your parking level before leaving; memory deletes "
    "that save file the second the elevator doors close."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
