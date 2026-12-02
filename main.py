"""Write one complete classic banana cake recipe to /output/entry.txt."""

import os

RECIPE = """ONE-POUND BANANA CAKE
1. Heat the oven to 350°F (175°C). Butter a 9-inch round pan and line the base.
2. Cream 1 lb (454 g) butter with 1 lb (454 g) sugar until pale, 4 minutes. Beat in 1 lb (454 g) eggs, about 8, one at a time. Mash 1 lb (454 g) very ripe bananas, skins nearly black, and stir in. Fold in 1 lb (454 g) flour sifted with 1 tsp baking soda and 1/2 tsp salt, just until the flour disappears.
3. Bake 50-55 minutes, until a skewer in the middle comes out clean and the top springs back.
4. Cool 10 minutes in the pan, then turn onto a rack.
Cut a slice: a soft, golden crumb, the smell of caramelised banana, and a flavour deeply banana, warm and buttery.
Variations: (1) Coconut and lime zest for a tropical cake. (2) As muffins, 20-22 minutes, with a brown-sugar oat crumble.
Tips: (1) Black-speckled bananas bring the moisture and flavour. (2) Stop when the flour is mixed in; overmixing makes a tough cake. (3) Test the centre, not the edge — the middle sets last."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
