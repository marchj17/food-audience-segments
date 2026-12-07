"""Latent class analysis of the W164 food items (StepMix 3.0.0).

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
Run directly to compare 1-7 segment models:  .venv/bin/python scripts/lca.py
Other scripts import prep() and fit().
"""
import numpy as np
import pandas as pd
from stepmix.stepmix import StepMix

from recode import SEG_ITEMS, load

MIN_PCT = 3.0  # end categories chosen by fewer than 3% of adults (weighted) merge into their neighbor
SEED = 42


def collapse_sparse(x, w, min_pct=MIN_PCT):
    """Merge rare end categories inward until both ends hold >= min_pct. Returns 0-indexed codes (NaN kept)."""
    levels = sorted(x.dropna().unique())
    share = lambda lv: w[x.isin(lv)].sum() / w[x.notna()].sum() * 100
    groups = [[lv] for lv in levels]
    while len(groups) > 2 and share(groups[0]) < min_pct:
        groups[1] = groups[0] + groups[1]; groups.pop(0)
    while len(groups) > 2 and share(groups[-1]) < min_pct:
        groups[-2] = groups[-2] + groups[-1]; groups.pop()
    code = {lv: i for i, g in enumerate(groups) for lv in g}
    return x.map(code), groups


def prep():
    """Return the data frame, the LCA input matrix (0-indexed, NaN = missing), weights, and the merge map."""
    df, _ = load()
    w = df["WEIGHT_W164"]
    X, merges = pd.DataFrame(index=df.index), {}
    for c in SEG_ITEMS:
        X[c], merges[c] = collapse_sparse(df[c], w)
    return df, X, w, merges


def fit(X, w, k, seed=SEED, n_init=20):
    model = StepMix(n_components=k, measurement="categorical_nan", n_init=n_init,
                    random_state=seed, progress_bar=0, verbose=0)
    model.fit(X.to_numpy(), sample_weight=w.to_numpy())
    return model


if __name__ == "__main__":
    df, X, w, merges = prep()
    for c, g in merges.items():
        print(f"{c:18s} groups (recoded values): {[[int(v) for v in grp] for grp in g]}")
    # every level keeps at least MIN_PCT at the ends, and only original missings are missing
    assert X.isna().sum().equals(df[SEG_ITEMS].isna().sum())

    rows = []
    for k in range(1, 8):
        m = fit(X, w, k)
        Xa = X.to_numpy()
        cls = m.predict(Xa)
        wshare = pd.Series(w.to_numpy()).groupby(cls).sum() / w.sum() * 100
        nraw = pd.Series(cls).value_counts()
        rows.append(dict(k=k, LL=m.score(Xa) * len(Xa), BIC=m.bic(Xa), SABIC=m.sabic(Xa), AIC=m.aic(Xa),
                         entropy=m.relative_entropy(Xa) if k > 1 else np.nan,
                         smallest_pct=wshare.min(), smallest_n=nraw.min()))
        print(f"k={k} done")
    res = pd.DataFrame(rows).round(2)
    print(res.to_string(index=False))
