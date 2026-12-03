#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — entry program.

Writes a complete classic banana cake recipe to /output/entry.txt
(1-1000 chars): one pound each of flour, butter, sugar, eggs and very
ripe bananas, amounts in pounds and grams, mixing and baking steps with
times and temperatures, two variation ideas, and three fail-proof tips
covering a moist crumb, an even rise, and banana flavour that comes
through.
"""

import os

RECIPE = (
    "ONE-POUND BANANA CAKE: 1 lb (454g) each plain flour, butter, sugar, "
    "eggs (about 9), very ripe bananas (about 4). Heat oven 180°C/350°F; "
    "grease and line a 23cm round tin. Cream butter and sugar until pale, "
    "4 min. Beat in eggs one at a time, then mashed bananas. Fold in flour "
    "with a pinch of salt; do not overmix. Bake 55-60 min until a skewer "
    "comes out clean and the top springs back. Cool 10 min in the tin, "
    "then on a rack. Variations: (1) stir in 100g dark chocolate chips; "
    "(2) swap half the sugar for brown sugar and add cinnamon. Tips: (1) "
    "use black-spotted bananas, greener fruit makes a dry, bland crumb; "
    "(2) weigh the eggs, a pound of eggs not a count keeps the rise even; "
    "(3) pull the cake when the skewer has moist crumbs, so it stays moist."
)


def main(out_dir: str | None = None) -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip() == text, "must not have leading/trailing whitespace"
    # MAKEFUN_OUTPUT_DIR exists only for local testing without touching
    # the shared /output mount; the sandbox always uses /output.
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
