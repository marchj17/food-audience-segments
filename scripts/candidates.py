"""Profile and stability-check candidate LCA solutions (4, 5, 6 segments).

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
Run:  .venv/bin/python -u scripts/candidates.py
Writes respondent-level assignments ONLY to data/processed/ (git-ignored).
"""
import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score

from lca import fit, prep

CANDIDATES = (4, 5, 6)
N_SPLITS = 3

# "High" answer per item, on the recoded scale (higher = more). Shown as weighted % of each segment.
HIGH = {
    "diet_healthy": ([4, 5], "Diet very/extremely healthy"),
    "imp_cost": ([4, 5], "Cost very/extremely important"),
    "imp_convenience": ([4, 5], "Convenience very/extremely important"),
    "imp_taste": ([5], "Taste extremely important"),
    "imp_health": ([4, 5], "Health very/extremely important"),
    "freq_home_cooked": ([6], "Home-cooked meal every day"),
    "freq_restaurant": ([4, 5, 6], "Restaurant weekly or more"),
    "freq_delivery": ([4, 5, 6], "Delivery/takeout weekly or more"),
    "know_healthy": ([4, 5], "Very/extremely confident what's healthy"),
    "easy_find_healthy": ([4, 5], "Easy to find healthy food nearby"),
    "price_pressure": ([4], "Food prices make eating healthy a lot harder"),
}


def profile(df, w, cls):
    out = {}
    for item, (lv, label) in HIGH.items():
        ok = df[item].notna()
        hit = df[item].isin(lv)
        col = {"Total": w[ok & hit].sum() / w[ok].sum() * 100}
        for s in sorted(np.unique(cls)):
            m = ok & (cls == s)
            col[f"S{s}"] = w[m & hit].sum() / w[m].sum() * 100
        out[label] = col
    tab = pd.DataFrame(out).T
    size = {"Total": 100.0, **{f"S{s}": w[cls == s].sum() / w.sum() * 100 for s in sorted(np.unique(cls))}}
    n = {"Total": len(cls), **{f"S{s}": int((cls == s).sum()) for s in sorted(np.unique(cls))}}
    return pd.concat([pd.DataFrame([size, n], index=["Weighted share %", "Respondents (n)"]), tab]).round(0)


if __name__ == "__main__":
    df, X, w, _ = prep()
    Xa = X.to_numpy()
    rng = np.random.default_rng(42)
    for k in CANDIDATES:
        full = fit(X, w, k)
        cls = full.predict(Xa)
        np.save(f"data/processed/lca_k{k}_classes.npy", cls)
        np.save(f"data/processed/lca_k{k}_probs.npy", full.predict_proba(Xa))  # profiles.py uses k=5 probs
        print(f"\n===== {k} segments =====")
        print(profile(df, w, pd.Series(cls, index=df.index)).to_string())

        aris = []
        for s in range(N_SPLITS):
            half = rng.permutation(len(X)) < len(X) // 2
            a = fit(X[half], w[half], k, seed=100 + s, n_init=10).predict(Xa)
            b = fit(X[~half], w[~half], k, seed=200 + s, n_init=10).predict(Xa)
            aris.append((adjusted_rand_score(a, b), adjusted_rand_score(a, cls), adjusted_rand_score(b, cls)))
            print(f"  split {s + 1}: half A vs half B ARI={aris[-1][0]:.2f}  A vs full={aris[-1][1]:.2f}  "
                  f"B vs full={aris[-1][2]:.2f}", flush=True)
        print(f"  mean A-vs-B ARI: {np.mean([x[0] for x in aris]):.2f}")
