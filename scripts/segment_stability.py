"""Per-segment stability for the chosen 5-segment LCA solution.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
For each random half-split, fit on each half, classify everyone, match each half-model segment to the
full-sample segment it overlaps most (Hungarian matching), and record the Jaccard overlap per segment.
Reading (Hennig 2007): < 0.5 dissolved, 0.6-0.75 a real pattern, > 0.75 stable.
Run:  .venv/bin/python -u scripts/segment_stability.py   (needs data/processed/lca_k5_classes.npy from candidates.py)
"""
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

from lca import fit, prep

K, N_SPLITS = 5, 5


def jaccard_matched(full, other, k):
    """Jaccard of each full-sample segment with its best-matched segment in `other` (one-to-one matching)."""
    J = np.array([[np.sum((full == i) & (other == j)) / np.sum((full == i) | (other == j)) for j in range(k)]
                  for i in range(k)])
    rows, cols = linear_sum_assignment(-J)
    return J[rows, cols]


if __name__ == "__main__":
    df, X, w, _ = prep()
    Xa = X.to_numpy()
    full = np.load(f"data/processed/lca_k{K}_classes.npy")
    assert len(full) == len(df) and set(np.unique(full)) == set(range(K))

    rng = np.random.default_rng(7)
    rows = []
    for s in range(N_SPLITS):
        half = rng.permutation(len(X)) < len(X) // 2
        for side, mask in (("A", half), ("B", ~half)):
            pred = fit(X[mask], w[mask], K, seed=300 + 2 * s + (side == "B"), n_init=10).predict(Xa)
            rows.append(jaccard_matched(full, pred, K))
            print(f"split {s + 1}{side}: " + "  ".join(f"S{i}={v:.2f}" for i, v in enumerate(rows[-1])), flush=True)

    J = pd.DataFrame(rows, columns=[f"S{i}" for i in range(K)])
    summary = pd.DataFrame({"mean": J.mean(), "min": J.min(), "share_runs_below_0.5": (J < 0.5).mean()}).round(2)
    print("\n" + summary.to_string())
