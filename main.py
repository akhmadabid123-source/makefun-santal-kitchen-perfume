"""Santal 33-inspired kitchen perfumery formula; deterministic, no network."""
import os

ENTRY = """Santal, Weighed Honestly — 10.00 g concentrate, inspired by Santal 33
TOP: cardamom oil 0.30 g; violet-leaf accord 0.20 g.
HEART: iris accord 0.80 g; violet accord 0.50 g; papyrus accord 0.70 g.
BASE: sandalwood oil 3.20 g; Virginia cedarwood 1.60 g; ambroxan 1.20 g; Iso E Super 1.00 g; leather accord 0.50 g. Total 10.00 g.
DILUTION: stir 2.00 g concentrate into 8.00 g perfumer's alcohol (20% EDP); scale x5 for 50 g.
METHOD: weigh base, then heart, then top into a glass bottle on a 0.01 g scale; swirl 2 minutes, add alcohol, cap and shake 30 seconds.
MACERATION: rest sealed, dark and cool 14 days; shake 10 seconds daily for week 1, then leave still; chill 24 hours, decant off any sediment, rest 48 hours before wearing.
PATCH TEST: dab a pea-sized drop inside the elbow, wait 24 hours; skip if it itches or reddens. Never on broken skin or near eyes; flammable — keep from flame; check each supplier's IFRA/usage limits before scaling up."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
