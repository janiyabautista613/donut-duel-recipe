#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun entry.

Writes one complete donut recipe for 1 kg of high-protein flour
to /output/entry.txt. Deterministic, stdlib only.
"""

import os

RECIPE = """Golden High-Protein Donuts (1 kg flour, makes 24)

Ingredients: 1 kg high-protein (bread) flour, 14 g instant yeast, 100 g sugar, 12 g salt, 2 large eggs, 480 ml warm whole milk (35°C), 80 g soft butter, oil for frying.

1. Mix flour, yeast, sugar and salt. Add eggs and warm milk; knead 10-12 minutes until smooth and elastic, then work in the butter until shiny.
2. Cover and proof 60-90 minutes at 24-27°C until doubled.
3. Roll to 1.5 cm, cut rings, proof 30-45 minutes until puffy.
4. Fry at 175-180°C, 60-90 seconds a side, until deep golden. Drain on a rack.

Glazes: (1) Vanilla: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla. (2) Chocolate: 150 g dark chocolate melted with 2 tbsp butter and 1 tbsp golden syrup.

Tips: (1) Keep oil at 175-180°C — cooler oil soaks in and makes donuts greasy. (2) Do not over-proof; puffy but springy means a full rise without collapse. (3) Rest the dough 10 minutes after kneading so strong flour relaxes, and glaze while warm so donuts stay soft.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
