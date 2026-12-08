#!/usr/bin/env python3
"""NoodleUpgrade — One Packet, One Genius Upgrade.

Writes one vivid sentence to /output/entry.txt: the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

Standard library only; no network, no third-party packages.
"""

import os

# The entry: one sentence, 138 characters. A heaped spoon of XO sauce —
# dried scallop, cured ham, chilli and smoke, a luxury condiment any cook
# can buy tonight — tossed through drained noodles so every strand turns
# glossy, briny-sweet and loud. It is a real restaurant trick, not an
# obvious egg, cheese or chilli-oil addition: XO sauce is the finishing
# move of a proper noodle shop, and it works on a packet tonight.
ENTRY = (
    "Fold a heaped spoon of XO sauce into the drained noodles and each "
    "strand turns glossy, briny-sweet, loud with dried scallop and cured ham."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
