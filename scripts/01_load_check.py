"""Load Pew ATP Wave 164 and check the file and weight are read correctly.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
Run from the project root:  .venv/bin/python scripts/01_load_check.py
"""
import pyreadstat

SAV = "data/raw/W164_Mar25/ATP W164.sav"
FOOD = ["DIETHLTHY", "FOODCHOICE_a", "FOODCHOICE_b", "FOODCHOICE_c", "FOODCHOICE_d",
        "EATWHERE_a", "EATWHERE_b", "EATWHERE_c", "KNOWHLTHY", "FINDHLTHY", "BUYHLTHY"]
FOOD = [f"{v}_W164" for v in FOOD]

# user_missing=True keeps Pew's 99 = "Don't know/Refused/Web blank" visible instead of silently blanking it
df, meta = pyreadstat.read_sav(SAV, user_missing=True)
w = df["WEIGHT_W164"]

# Structure (Pew topline: N=5,123)
assert len(df) == 5123, len(df)
assert df["QKEY"].is_unique
assert abs(w.sum() - len(df)) < 0.5, w.sum()  # Pew scales the weight to sum to the sample size
assert df[FOOD].notna().all().all(), "a core food item has a skip; it was expected to be asked of all"

# Pew topline, DIETHLTHY: Extremely 2, Very 18, Somewhat 59, Not too 17, Not at all 3
pct = w.groupby(df["DIETHLTHY_W164"]).sum() / w.sum() * 100
assert [round(pct[k]) for k in (1, 2, 3, 4, 5)] == [2, 18, 59, 17, 3], pct.round(1).to_dict()

print(f"OK: {len(df):,} respondents, weight sums to {w.sum():,.1f}, DIETHLTHY matches Pew's topline")
print("DIETHLTHY weighted %:", pct.round(1).to_dict())
