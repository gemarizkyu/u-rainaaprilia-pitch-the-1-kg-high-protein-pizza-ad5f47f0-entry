"""Write one short pitch for the 1 kg high-protein pizza to entry.txt.

Deterministic: the same pitch, byte for byte, on every run. No randomness,
no network, no clock, no input files. The pitch names the ingredients and
amounts that carry a whole kilo of pizza to ~130 g of protein, stays practical
for a home oven, and sells the eating.

Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
This pitch is 506 characters (507 with the trailing newline).
"""

import os

PITCH = (
    "One kilo of pizza, 130 grams of protein, zero compromise. "
    "Mix 250g Greek yogurt with 200g self-raising flour into a soft dough — "
    "five minutes, no yeast, no waiting. "
    "Spread 100g passata, load 200g shredded chicken breast and 150g low-fat mozzarella, "
    "scatter oregano and chilli flakes. "
    "Bake at 220°C for 12 minutes until the crust turns golden and the cheese bubbles. "
    "Juicy, cheesy, properly filling — a whole pizza you can finish tonight "
    "and still smash your protein goal. One tray, one oven, dinner sorted."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
