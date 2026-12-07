"""Accuracy check 1: recompute Pew's published W164 figures from the microdata.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
Published figures come from Pew's toplines:
  food: https://www.pewresearch.org/wp-content/uploads/sites/20/2025/05/PS_25.05.07_food-and-eating_topline.pdf
  social media: https://www.pewresearch.org/wp-content/uploads/sites/20/2025/11/PI_2025.11.20_Social-Media-Use_ATP_TOPLINE.pdf
Run from the project root:  .venv/bin/python scripts/02_reproduce_pew.py
"""
import pyreadstat

df, _ = pyreadstat.read_sav("data/raw/W164_Mar25/ATP W164.sav", user_missing=True)
MAIN, SOCIAL = "WEIGHT_W164", "WEIGHT_W164_SOCIALMEDIA"

# (variable, answer code, Pew's published %, weight, label). Base = everyone asked the question,
# including "no answer" (99), as in Pew's toplines.
PUBLISHED = [
    ("DIETHLTHY", 3, 59, MAIN, "Diet is somewhat healthy"),
    ("FOODCHOICE_a", 1, 28, MAIN, "Cost extremely important"),
    ("FOODCHOICE_b", 2, 35, MAIN, "Convenience very important"),
    ("FOODCHOICE_c", 2, 50, MAIN, "Taste very important"),
    ("FOODCHOICE_d", 3, 40, MAIN, "Health somewhat important"),
    ("EATWHERE_a", 1, 52, MAIN, "Home-cooked meal every day"),
    ("EATWHERE_b", 4, 34, MAIN, "Restaurant a few times a month"),
    ("EATWHERE_c", 6, 10, MAIN, "Delivery/takeout never"),
    ("KNOWHLTHY", 3, 42, MAIN, "Somewhat confident knowing healthy foods"),
    ("FINDHLTHY", 1, 31, MAIN, "Very easy to find healthy food nearby"),
    ("BUYHLTHY", 1, 62, MAIN, "Healthy food a lot more expensive"),
    ("BUYHLTHY2", 1, 35, MAIN, "Cost makes eating healthy a lot more difficult (asked if pricier)"),
    ("SMUSE_a", 2, 29, SOCIAL, "Doesn't use Facebook"),
    ("SMUSE_i", 2, 63, SOCIAL, "Doesn't use TikTok"),
    ("SMFREQ_a", 1, 37, SOCIAL, "Uses Facebook several times a day (all adults)"),
]

rows, worst = [], 0.0
for var, code, published, wname, label in PUBLISHED:
    col = df[f"{var}_W164"]
    asked = col.notna() | var.startswith("SMFREQ")  # SMFREQ topline is "based on all adults"
    w = df.loc[asked, wname]
    ours = w[col[asked] == code].sum() / w.sum() * 100
    diff = ours - published
    worst = max(worst, abs(diff))
    rows.append(f"| {label} | {var} | {published} | {ours:.1f} | {diff:+.1f} |")

print("| Figure | Variable | Pew | Ours | Diff |\n|---|---|---|---|---|")
print("\n".join(rows))
# A rounded published value can be off by up to 0.5 from the exact figure; allow a little slack.
assert worst < 0.6, f"largest gap {worst:.2f} points is more than rounding"
print(f"\nOK: {len(PUBLISHED)} published figures reproduced; largest gap {worst:.2f} points")
