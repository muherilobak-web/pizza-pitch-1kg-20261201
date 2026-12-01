"""Write a one-paragraph English pitch for a 1kg high-protein pizza.

Standard library only. Deterministic: every run writes identical text to
/output/entry.txt. The output folder is created if missing; it is never
removed.
"""

import os

# Design note: the pitch sells a 1 kg pizza by its build, not by a diet
# claim. The crust is 200 g strong flour + 200 g fat-free Greek yogurt
# + one 50 g egg; toppings are 200 g shredded chicken, 120 g low-fat
# mozzarella and 230 g tomato sauce with peppers, mushrooms and onion,
# so the components sum to exactly 1000 g with about 139 g protein.
# The paragraph is written in three beats — problem ("taste like
# punishment"), build (ingredients + protein), payoff (texture, bake,
# "real pizza, no compromise") — so a reader gets the recipe, the
# number, and the eating experience in one breath.

PITCH = (
    "Most protein pizzas taste like punishment. Not this one. "
    "A 1kg pizza built on 200g strong flour, 200g fat-free Greek yogurt "
    "and one 50g egg, topped with 200g shredded chicken, 120g low-fat "
    "mozzarella and 230g tomato sauce with peppers, mushrooms and onion "
    "\u2014 about 139g protein in all. "
    "The crust bakes crisp outside, soft inside; the sauce stays bright "
    "and fresh, the cheese melts properly, and the chicken is savoury "
    "and filling. "
    "Shop-bought ingredients, a home oven at 220\u00b0C, 12\u201315 minutes. "
    "Real pizza, no compromise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
