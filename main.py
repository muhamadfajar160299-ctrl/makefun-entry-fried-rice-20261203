#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe: write one complete recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = """SMOKY MISO-BUTTER FRIED RICE (serves 2)
Sauce: 2 tbsp soy sauce, 1 tbsp kecap manis, 1 tbsp white miso, 1 tsp sesame oil, 1 tsp sugar.
Base: 3 cups day-old jasmine rice, 2 eggs, 150 g diced chicken thigh, 1 cup peas and carrots, 4 garlic cloves, 1 tbsp grated ginger, 3 scallions, 1 tbsp butter.
1. Whisk the sauce. 2. Screaming-hot wok, 1 tbsp oil, sear chicken 3 min; set aside. 3. Scramble eggs 1 min; set aside. 4. Fry garlic, ginger and white scallion parts 30 sec. 5. Add rice, press flat, leave untouched 2 min for a smoky crust, then toss. 6. Melt the butter, pour sauce around the edges, toss 1 min. 7. Fold in chicken, egg and veg; cook 2 min. Rest 1 min, top with scallion greens.
Variations: swap chicken for prawns (sear 2 min) or crispy tofu; crown with a fried egg and chilli crisp.
Tips: 1. Day-old cold rice only - fresh rice steams and clumps. 2. Hottest wok, small batches, never crowd the pan. 3. Leave the rice still to char, then toss - that pause is the smoke."""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (Path(__file__).resolve().parent / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
