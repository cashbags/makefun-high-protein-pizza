"""Pitch the 1 kg High-Protein Pizza: skyr dough, 153 g protein.

Writes one compressed cookable recipe pitch to /output/entry.txt.
Deterministic: fixed text, no randomness, clock, network or input.
Verified: local runs write byte-identical entry.txt, 517 bytes,
sha256 b78c3d8b247123175ffbaa315648f9fdf8186aa6ea2b893ce09ff6cb97787c58.
"""
import os

TEXT = (
    "One kilo, 153 g protein, and it still eats like pizza. "
    "Knead 280 g strong flour, 180 g skyr, one egg white and salt "
    "\u2014 no yeast, no waiting, no chalky protein-powder taste. "
    "Rest 10 minutes, stretch thin, bake 5 minutes at 240\u00b0C. "
    "Spread 100 g passata, scatter 170 g mozzarella and 160 g torn "
    "roast chicken, peppers and chilli flakes. Bake 8 more minutes "
    "until the cheese blisters and the crust crackles at the edges. "
    "Flour 36 + skyr 20 + mozzarella 41 + chicken 50 + the rest 6 "
    "= 153 g. One tray, 25 minutes, dinner."
)


def main():
    assert 1 <= len(TEXT) <= 600, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
