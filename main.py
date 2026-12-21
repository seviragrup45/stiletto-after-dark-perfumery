"""Stiletto After Dark: a 30.0g inspired-by kitchen perfumery recipe.

Writes one recipe (at most 1000 characters) to /output/entry.txt.
Only the seven public Good Girl notes are used; this is an inspired-by
recipe, not the original formula.
"""

import os

# Grams of fragrance oil/absolute per note. Floral heart heaviest,
# coffee/cacao in the middle, sweet almond/tonka/vanilla base.
NOTES = [
    ("tuberose", 1.2),
    ("jasmine sambac", 1.0),
    ("almond", 0.9),
    ("tonka bean", 0.8),
    ("vanilla", 0.8),
    ("coffee", 0.7),
    ("cacao", 0.6),
]
ALCOHOL_G = 24.0  # perfumer's alcohol 96%; 6.0g concentrate = 20%


def build_entry() -> str:
    concentrate = round(sum(grams for _, grams in NOTES), 1)
    assert concentrate == 6.0, concentrate
    assert concentrate + ALCOHOL_G == 30.0
    weighed = ", ".join(f"{name} {grams:.1f}g" for name, grams in NOTES)
    lines = [
        "Stiletto After Dark - inspired-by, not the original. "
        "Makes 30.0g perfume (20%).",
        f"Fragrance oils/absolutes on a 0.1g kitchen scale: {weighed} "
        f"(concentrate {concentrate:.1f}g); "
        f"perfumer's alcohol 96% {ALCOHOL_G:.1f}g.",
        "1) In a clean glass bottle add tonka, vanilla, cacao, almond, "
        "coffee, then jasmine, tuberose last, so the bright floral heart "
        "sits over the sweet base.",
        "2) Cap, swirl 30 seconds, rest 48 hours dark: coffee's sharp "
        "edge softens and almond-tonka-vanilla meld before alcohol.",
        "3) Add alcohol, cap, shake 10 seconds. Cure 14 days dark at "
        "18-22C, shaking 10 seconds daily the first 7 days, then "
        "undisturbed.",
        "4) Paper-filter into a labelled spray bottle, dated; wait 24 "
        "hours before first wear. Too floral? Next batch swap 0.2g "
        "tuberose for vanilla.",
        "Safety: patch-test 1 spray on inner elbow, wait 24 hours; stop "
        "if redness/itch. Never broken skin, eyes or mouth. Flammable: "
        "keep from flame, heat, children.",
    ]
    entry = "\n".join(lines)
    assert 1 <= len(entry) <= 1000, len(entry)
    for name, _ in NOTES:
        assert name.split()[0] in entry
    return entry


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
