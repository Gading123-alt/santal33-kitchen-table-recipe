import os

ENTRY = (
    "Santal 33, 100.00g batch (20% concentrate). Weigh (0.01g scale): "
    "perfumer's ethanol 80.00g; ambroxan (ambrox) 5.00g; "
    "Iso E Super 3.60g; Hedione 1.00g; Javanol sandalwood 3.00g; cedarwood (cedar) 2.00g; "
    "alpha-ionone (violet) 1.50g; iris accord (orris) 1.40g; cardamom oil 0.90g; "
    "Suederal leather accord 0.80g (keep under 1g); papyrus accord 0.80g. Sum = 100.00g. "
    "1) Amber bottle: ambroxan, Javanol, leather, papyrus + half ethanol; swirl till clear "
    "(warm water bath, no flame). 2) Add Iso E, Hedione, cedar, violet, iris, cardamom last, "
    "then rest; shake 1 min. 3) Cure/macerate 3 weeks dark/cool; shake daily week 1, "
    "then still. 4) Chill 2h, filter to spray bottle, rest 48h. "
    "Arc: cardamom, iris-violet powder, dry sandalwood-leather-ambrox. "
    "Too sharp? Cut cardamom+leather 0.20g each, +0.40g ethanol. Too powdery? "
    "Cut ionone 0.30g, add ethanol. Weak trail? Raise ambroxan 0.50g, cut ethanol. "
    "Patch test: dab inner elbow, wait 24h; stop if red/itchy. "
    "Keep from eyes, broken skin, flame."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
