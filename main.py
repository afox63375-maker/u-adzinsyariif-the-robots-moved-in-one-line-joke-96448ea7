#!/usr/bin/env python3
"""Write a one-line joke about robots taking over daily life."""

import os

JOKE = (
    "My label printer has labelled every drawer, shelf and charger "
    "in the house — including me, now officially filed as "
    "'miscellaneous, do not move'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
