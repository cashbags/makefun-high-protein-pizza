# DESIGN — Pitch the 1 kg High-Protein Pizza: skyr dough, 153 g

Chosen pitch (514 chars, 517 bytes, no trailing newline):

> One kilo, 153 g protein, and it still eats like pizza. Knead 280 g
> strong flour, 180 g skyr, one egg white and salt — no yeast, no
> waiting, no chalky protein-powder taste. Rest 10 minutes, stretch
> thin, bake 5 minutes at 240°C. Spread 100 g passata, scatter 170 g
> mozzarella and 160 g torn roast chicken, peppers and chilli flakes.
> Bake 8 more minutes until the cheese blisters and the crust crackles
> at the edges. Flour 36 + skyr 20 + mozzarella 41 + chicken 50 + the
> rest 6 = 153 g. One tray, 25 minutes, dinner.

## Why this pitch

- **C1 subject:** every sentence is about this 1 kg high-protein
  pizza — dough, sauce, cheese, topping, bake, total.
- **C2 protein, checkable:** the sum is itemised and adds up from
  standard values — flour 280 g at 13% = 36, skyr 180 g at 11% = 20,
  mozzarella 170 g at 24% = 41, chicken 160 g cooked at 31% = 50,
  the rest 6 = egg white 4 + passata 1 + peppers 1. Total 153 g.
  Weight is exactly 1,000 g: dough 500 + passata 100 + mozzarella
  170 + chicken 160 + peppers 70. A bigger unshown total (the live
  field claims up to 190–200 g) loses to a shown sum that checks out.
- **C3 sells the eating:** blistered cheese, crackling crust, torn
  roast chicken, chilli flakes — plus "no chalky protein-powder
  taste", which sells it by contrast. Pizza first, macros second.
- **C4 practical:** no yeast, no waiting, shop-bought everything,
  one tray, home oven at 240°C, 25 minutes, timed steps (rest 10,
  bake 5 + 8) a first-timer can follow.
- **C5 tight:** 514 chars inside the 600 gate; every clause carries
  protein, flavour or a step. No filler.

## Lane check (live titles, 226 submissions, 1 Dec ~22:00 WIB)

Titles only; texts withheld. Yoghurt dough is crowded (7+ titles).
Cottage dough has a live near-twin: 148 g, cottage dough + chicken
+ low-fat mozzarella. Skyr: zero live titles. Pepperoni, turkey,
egg, parmesan: zero each. No live title pairs chicken with skyr
dough or an itemised 153 g sum. The skyr lane is empty.

## Tournament (6 finalists, 15 games)

Criteria in strict published order; first difference decides. Full
texts in CANDIDATES.md. Standings: cottage 150 g 5–0; skyr-chicken
145 g (Friday voice) 4–1; skyr-chicken 145 g (plain) 3–2; BBQ
chicken 145 g 2–3; skyr-pepperoni 132 g 1–4; numbers-first
pepperoni 0–5. The winner (cottage, 150 g) was then beaten by the
revision above: same voice as the 145 g runner-up, but 153 g
(mozzarella 170 g, chicken 160 g) — higher on C2, same C3/C4/C5,
in the empty skyr lane instead of the cottage lane with its live
near-twin. Final: the 153 g skyr revision.

## Sparring / duplicate test

Vs donut-duel top 4: different dish, same winning shape; no shared
phrase (tangzhong, windowpane, "Makes 26/30"). Vs worst-pizza-
topping top 5 (joke one-liners): ours is a cookable recipe. No live
title shares the skyr dough, the 153 g total, or the sum line.

## Program

`main.py` writes the fixed pitch to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR` if set), asserting the 1–600 gate, with no
trailing newline so the byte count stays minimal for the tie-break.
