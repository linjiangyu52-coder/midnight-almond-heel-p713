#!/usr/bin/env python3
"""Write a short Good Girl-inspired kitchen perfumery recipe.

Only the public notes from the brief are used: almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao and vanilla. This is an original
inspired-by formula, not the commercial fragrance or its formula.
The finished recipe text stays within the brief's 1000-character limit.
"""

import os
from pathlib import Path

# (ingredient, grams) in mixing order: warm base first, bright top last.
INGREDIENTS = [
    ("Tonka bean", 0.80),
    ("Cacao", 0.45),
    ("Vanilla", 0.55),
    ("Tuberose", 1.35),
    ("Jasmine sambac", 1.20),
    ("Almond", 0.90),
    ("Coffee", 0.75),
    ("Perfumer's alcohol (95% ethanol)", 24.00),
]

PUBLIC_NOTES = {"almond", "coffee", "tuberose", "jasmine sambac",
                "tonka bean", "cacao", "vanilla"}


def build_recipe() -> str:
    lines = [
        "Midnight Almond Heel: 30.00 g inspired-by kitchen perfume, 20% concentrate.",
        "Cosmetic-grade, alcohol-soluble single-note accords only (not food extracts);",
        "0.01 g scale, clean dry glass bottle, tare before every pour. Grams, in order:",
    ]
    lines += [f"- {name}: {grams:.2f} g" for name, grams in INGREDIENTS]
    lines += [
        "Almond-coffee sparkle, creamy tuberose-jasmine heart, tonka-cacao-vanilla base.",
        "Mix in listed order: swirl 30 s after base and florals, coffee last. Add half",
        "the alcohol, cap, shake gently 1 min; rest 10 min, add rest, shake, date-label.",
        "Macerate 14 days cool/dark, shaking daily in week one; cure 7 more days",
        "untouched (21 total) before judging. Harsh at first is normal.",
        "Safety: stay under each supplier's skin-use limit. Patch-test a drop on inner",
        "elbow, wait 24 h; skip if red, itchy or burning. Keep from flames, eyes,",
        "broken skin and children. A home experiment, not a product.",
    ]
    return "\n".join(lines) + "\n"


def check(recipe: str) -> None:
    total = sum(grams for _, grams in INGREDIENTS)
    assert abs(total - 30.00) < 1e-9, total
    concentrate = total - INGREDIENTS[-1][1]
    assert abs(concentrate / total - 0.20) < 1e-9
    lowered = recipe.lower()
    for note in PUBLIC_NOTES:
        assert note in lowered, f"missing public note: {note}"
    assert len(recipe) <= 1000, f"recipe is {len(recipe)} characters, over 1000"


def main() -> None:
    recipe = build_recipe()
    check(recipe)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "artifact.txt"
    out_file.write_text(recipe, encoding="utf-8")
    os.chmod(out_file, 0o644)
    print(recipe, end="")


if __name__ == "__main__":
    main()
