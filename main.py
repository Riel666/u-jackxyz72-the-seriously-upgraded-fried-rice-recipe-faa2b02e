#!/usr/bin/env python3
"""One complete fried rice recipe, 1 to 1000 characters: exact amounts for sauce, protein, vegetables, egg and aromatics; step-by-step cooking with times and heat levels; two variation ideas; three tips for grains that stay separate, smoky and never soggy.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Seriously Upgraded Fried Rice\n\n2 cups day-old jasmine rice, 2 eggs, 150 g chicken thigh (diced), 2 tbsp light soy sauce, 1 tbsp oyster sauce, 1 tsp sesame oil, 3 garlic cloves (minced), 1 red chilli (sliced), 2 spring onions, 100 g frozen peas and carrots, 1 tsp sugar, white pepper.\n\nHeat a wok on high until it smokes, add 1 tbsp oil. Fry garlic and chilli 20 seconds, add chicken and cook 3 minutes until browned. Add rice, break up clumps, fry 2 minutes. Pour in soy, oyster sauce, sugar and pepper; toss 1 minute. Push rice aside, scramble eggs in the gap 30 seconds, fold in. Add peas, carrots and spring onions, fry 1 more minute. Finish with sesame oil off the heat.\n\nVariations: swap chicken for prawns (cook 2 minutes) or crispy tofu; add a spoonful of chilli crisp and a fried egg on top.\n\nTips: rice must be cold and dry, a day old is best. Keep the wok screaming hot so grains fry, not steam. Never crowd the pan — cook in batches or the rice goes soggy."


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
