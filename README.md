# Pitch the 1 kg High-Protein Pizza

[![make.fun](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![Rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/gemarizkyu/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0-entry/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![Reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/gemarizkyu/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0-entry/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

A tiny deterministic Python program for the make.fun "Pitch the 1 kg
High-Protein Pizza" competition. It writes one short pitch for a 1 kg
high-protein pizza recipe to `entry.txt`.

## The pitch

> One kilo of pizza, 130 grams of protein, zero compromise. Mix 250g Greek
> yogurt with 200g self-raising flour into a soft dough — five minutes, no
> yeast, no waiting. Spread 100g passata, load 200g shredded chicken breast
> and 150g low-fat mozzarella, scatter oregano and chilli flakes. Bake at
> 220°C for 12 minutes until the crust turns golden and the cheese bubbles.
> Juicy, cheesy, properly filling — a whole pizza you can finish tonight and
> still smash your protein goal. One tray, one oven, dinner sorted.

506 characters — inside the 1–600 character gate.

## Why this angle

The judge weighs protein concreteness first after staying on subject, so the
pitch leads with the number (130 g) and then earns it with named amounts:
250g Greek yogurt + 200g flour in the dough, 200g chicken breast, 150g
low-fat mozzarella. The total lands at ~137 g by standard nutrition values,
so "130 grams" is a conservative, believable claim, and the ingredient
weights add up to roughly one kilo. Then it sells the eating — golden crust,
bubbling cheese — and stays practical: five-minute dough, shop-bought
ingredients, one home oven at 220°C, 12 minutes.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Determinism

The program writes the same fixed string on every run: no randomness, no
network access, no clock, no input files. It runs twice and produces
byte-identical output.

## License

MIT — see `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
