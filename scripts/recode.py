"""Recode the W164 food items used for segmentation.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
Other scripts import it:  from recode import load, SEG_ITEMS
Run it directly to check it:  .venv/bin/python scripts/recode.py

Rules (see docs/validation.md):
- 99 ("Don't know/Refused/Web blank") -> missing. Nobody is dropped here.
- Every item is flipped so a HIGHER number means MORE of the thing in its name.
- BUYHLTHY + its follow-up BUYHLTHY2 are combined into one item everyone has: price_pressure.
"""
import numpy as np
import pyreadstat

SAV = "data/raw/W164_Mar25/ATP W164.sav"

# new name: (Pew variable, number of answer options). Pew codes 1 = most (e.g. "Extremely"), so flip with (n + 1 - x).
FLIP = {
    "diet_healthy":       ("DIETHLTHY_W164", 5),     # 5 = extremely healthy
    "imp_cost":           ("FOODCHOICE_a_W164", 5),  # 5 = extremely important
    "imp_convenience":    ("FOODCHOICE_b_W164", 5),
    "imp_taste":          ("FOODCHOICE_c_W164", 5),
    "imp_health":         ("FOODCHOICE_d_W164", 5),
    "freq_home_cooked":   ("EATWHERE_a_W164", 6),    # 6 = every day, 1 = never
    "freq_restaurant":    ("EATWHERE_b_W164", 6),
    "freq_delivery":      ("EATWHERE_c_W164", 6),
    "know_healthy":       ("KNOWHLTHY_W164", 5),     # 5 = extremely confident
    "easy_find_healthy":  ("FINDHLTHY_W164", 5),     # 5 = very easy
}
SEG_ITEMS = list(FLIP) + ["price_pressure"]


def load():
    """Return the full W164 data frame plus the recoded segmentation items, and the metadata."""
    df, meta = pyreadstat.read_sav(SAV, user_missing=True)
    for new, (var, n) in FLIP.items():
        x = df[var].where(df[var] != 99)  # 99 -> NaN
        df[new] = n + 1 - x

    # price_pressure: 1 = healthy food not more expensive, 2 = pricier but not harder to eat healthy,
    # 3 = a little harder, 4 = a lot harder. BUYHLTHY2 was only asked if BUYHLTHY = 1 or 2 (more expensive).
    b1, b2 = df["BUYHLTHY_W164"], df["BUYHLTHY2_W164"]
    df["price_pressure"] = np.select(
        [b1.isin([3, 4, 5]), b2 == 3, b2 == 2, b2 == 1],
        [1, 2, 3, 4],
        default=np.nan,  # 99 on either question
    )
    return df, meta


if __name__ == "__main__":
    df, _ = load()
    for new, (var, n) in FLIP.items():
        vals = set(df[new].dropna().unique())
        assert vals <= set(range(1, n + 1)), (new, vals)
        assert df[new].isna().sum() == (df[var] == 99).sum(), new          # only 99s became missing
        assert (df.loc[df[var] == 1, new] == n).all(), new                 # Pew's top code -> our top value
    pp = df["price_pressure"]
    assert pp.isna().sum() == (df["BUYHLTHY_W164"] == 99).sum() + (df["BUYHLTHY2_W164"] == 99).sum()
    assert (pp == 1).sum() == df["BUYHLTHY_W164"].isin([3, 4, 5]).sum()

    w = df["WEIGHT_W164"]
    complete = df[SEG_ITEMS].notna().all(axis=1)
    print(f"OK: {len(SEG_ITEMS)} items recoded. Complete on all items: {complete.sum():,} of {len(df):,} "
          f"({w[complete].sum() / w.sum() * 100:.1f}% weighted)")
    print("price_pressure weighted %:",
          (w.groupby(pp).sum() / w[pp.notna()].sum() * 100).round(1).to_dict())
