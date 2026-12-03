#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Entrypoint for make.fun bounty
u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Writes ONE complete fried rice recipe to /output/entry.txt:
brown-butter miso sauce, charred corn, chilli crisp, a crispy-edged
egg, spring onion and lime. Exact amounts, timed steps with heat
levels, exactly two variations, exactly three tips. The text is
1-1000 characters under both LF and CRLF counting.
"""

import os

RECIPE = """Brown-Butter Miso Fried Rice

Sauce: 1 tbsp white miso, 1 tbsp light soy, 1 tsp mirin, 1 tsp sesame oil, 1 tsp chilli crisp.
Chicken 150g thigh, diced. Veg: 100g corn, 80g peas. Eggs 2. Aromatics: 3 garlic cloves, 1 tbsp ginger, 3 spring onions. Rice 400g day-old, cold.

1. Brown 30g butter on high, 2 min. 2. Fry chicken 3 min; remove. 3. Char corn 2 min untouched, highest heat. 4. Medium heat: garlic, ginger, onion whites, 30 sec. 5. Add rice, spread thin, crisp 90 sec, toss. 6. Sauce round the pan edge, toss 1 min; scramble 1 egg in, fold through with chicken and peas, 1 min. 7. Fry second egg in butter 2 min till edges crisp; rest on top. Top with greens, lime.

Variation 1: Prawns — 150g prawns instead, plus lime zest.
Variation 2: Veggie — 150g smoked tofu and mushrooms instead.

Tip 1: Cold day-old rice; warm rice steams and clumps.
Tip 2: Screaming-hot wok, rice thin, don't stir—let it char.
Tip 3: Sauce round the edge, never on top, so grains fry, not steam.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
