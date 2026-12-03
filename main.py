#!/usr/bin/env python3
"""Bonito Miso-Butter Fried Rice.

Entrypoint for make.fun bounty
u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Writes ONE complete fried rice recipe to /output/entry.txt:
brown-butter miso sauce, charred corn, chilli crisp, a crispy-edged
egg, spring onion and lime. Exact amounts, timed steps with heat
levels, exactly two variations, exactly three tips. The text is
1-1000 characters under both LF and CRLF counting.
"""

import os

RECIPE = """Bonito Miso-Butter Fried Rice
Sauce (whisk): 1 tbsp white miso, 1 tbsp light soy, 1 tsp mirin, 1 tsp rice vinegar, 1 tsp chilli crisp.
Protein: 200g chicken thigh, diced. Veg: 120g corn, 80g peas. Egg: 2, beaten. Aromatics: 4 garlic cloves, sliced; 1 tbsp ginger; 3 spring onions. Rice: 400g day-old.
1. Medium: garlic in 30g butter 3 min till golden; strain, keep butter.
2. High, 1 tbsp oil: chicken 4 min; remove.
3. Max heat: char corn 2 min, untouched.
4. Medium, 1 tbsp that butter: ginger, whites 30 sec.
5. High: rice pressed thin, 90 sec untouched; toss; repeat.
6. Push rice aside; scramble eggs 45 sec; fold in.
7. Chicken, peas, sauce round pan edge; toss 1 min.
8. Off heat: rest of butter, garlic chips, 5g bonito, onion greens.
Variation 1: 200g prawns + lime zest.
Variation 2: smoked tofu + mushrooms, 200g each.
Tip 1: Day-old cold rice; warm rice clumps.
Tip 2: Thin layer, hot pan, don't stir—let it char.
Tip 3: Sauce on the hot edge: grains fry, not steam.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
