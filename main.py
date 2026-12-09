#!/usr/bin/env python3
"""Madam Moiselle perfume DIY recipe entry (make.fun program/v1).

Writes one short DIY recipe for an original 'inspired by' recreation of
Madam Moiselle perfume to /output/entry.txt. Pure standard library.
"""

import os

RECIPE = (
    "Madam Moiselle DIY: 20 drops in 7ml alcohol: top orange, mandarin, "
    "bergamot, orange blossom; heart Turkish rose, jasmine, ylang ylang, "
    "mimosa; base patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4wks in dark, shake weekly, filter. Patch-test; avoid eyes/skin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
