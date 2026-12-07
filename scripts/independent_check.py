"""Accuracy check 4: recompute segment sizes, food traits and media use from the raw
W164 .sav and the saved k=5 class assignments, written without reading the build code.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb 24 - Mar 2, 2025).
Writes aggregated results only to outputs/independent_check.csv.
Run: .venv/bin/python scripts/independent_check.py
"""
import numpy as np
import pandas as pd
import pyreadstat

SAV = "data/raw/W164_Mar25/ATP W164.sav"
CLASSES = "data/processed/lca_k5_classes.npy"
OUT = "outputs/independent_check.csv"
NAMES = {4: "Healthy home cooks", 2: "Squeezed home cooks", 1: "Easygoing diners-out",
         0: "Takeout regulars", 3: "Everything-matters enthusiasts"}
MIN_N = 150

# (label, variable, codes counted as "yes"). Code 99 = DK/Refused/Web blank -> dropped from the base.
FOOD = [
    ("Diet extremely/very healthy", "DIETHLTHY", [1, 2]),
    ("Diet not too/not at all healthy", "DIETHLTHY", [4, 5]),
    ("Cost extremely/very important", "FOODCHOICE_a", [1, 2]),
    ("Convenience extremely/very important", "FOODCHOICE_b", [1, 2]),
    ("Taste extremely/very important", "FOODCHOICE_c", [1, 2]),
    ("Taste extremely important", "FOODCHOICE_c", [1]),
    ("Health extremely/very important", "FOODCHOICE_d", [1, 2]),
    ("Home-cooked meal every day", "EATWHERE_a", [1]),
    ("Eat at restaurant weekly or more", "EATWHERE_b", [1, 2, 3]),
    ("Eat at restaurant a few times a year or never", "EATWHERE_b", [5, 6]),
    ("Delivery/takeout weekly or more", "EATWHERE_c", [1, 2, 3]),
    ("Delivery/takeout a few times a year or never", "EATWHERE_c", [5, 6]),
    ("Extremely/very confident knowing what's healthy", "KNOWHLTHY", [1, 2]),
    ("Healthy food very/somewhat easy to find nearby", "FINDHLTHY", [1, 2]),
    ("Healthy food somewhat/very difficult to find nearby", "FINDHLTHY", [4, 5]),
    ("Food prices make eating healthy a lot harder", "BUYHLTHY2", [1]),
    ("Food prices make eating healthy harder (a lot or a little)", "BUYHLTHY2", [1, 2]),
]
MEDIA = [("Uses Facebook", "SMUSE_a"), ("Uses YouTube", "SMUSE_b"),
         ("Uses X", "SMUSE_c"), ("Uses TikTok", "SMUSE_i")]


def wpct(yes, valid, w):
    """Weighted % of `valid` rows where `yes` is true."""
    return 100 * (w * (yes & valid)).sum() / (w * valid).sum()


def kish_deff(w):
    return len(w) * (w ** 2).sum() / w.sum() ** 2


def moe(p, n, deff):
    """95% margin of error in points for a proportion p (0-1), Pew-style: SRS error x design effect."""
    return 100 * 1.96 * np.sqrt(deff * p * (1 - p) / n)


df, _ = pyreadstat.read_sav(SAV, user_missing=True)
seg = np.load(CLASSES)
assert len(seg) == len(df) == 5123, "assignments must line up with the .sav rows"
w, wsm = df["WEIGHT_W164"].to_numpy(), df["WEIGHT_W164_SOCIALMEDIA"].to_numpy()
assert abs(w.sum() - 5123) < 0.01 and abs(wsm.sum() - 5123) < 0.01

# BUYHLTHY2 was asked only of those who said healthy food got more expensive (BUYHLTHY 1-2).
# Not asked -> "not harder" so the % is of all adults; 99 on either question stays missing.
asked = df["BUYHLTHY_W164"].isin([1, 2])
assert df.loc[~asked, "BUYHLTHY2_W164"].isna().all() and df.loc[asked, "BUYHLTHY2_W164"].notna().all()
df.loc[df["BUYHLTHY_W164"].isin([3, 4, 5]), "BUYHLTHY2_W164"] = 3

deff = kish_deff(w)
assert round(moe(0.5, len(w), deff), 1) == 1.5, "should reproduce Pew's full-sample +/-1.5"
deff_sm = kish_deff(wsm)
assert round(moe(0.5, len(wsm), deff_sm), 1) == 1.6, "should reproduce Pew's social media +/-1.6"

rows = []
for k, name in NAMES.items():
    m = seg == k
    share = w[m].sum() / w.sum()
    # moe = segment share; moe_within = a 50% estimate inside the segment
    rows.append(dict(segment=name, measure="Share of adults", pct=100 * share,
                     moe=moe(share, len(w), deff), moe_within=moe(0.5, m.sum(), deff), n=int(m.sum())))
    assert m.sum() >= MIN_N, f"{name} below minimum n"
shares = sum(r["pct"] for r in rows)
assert abs(shares - 100) < 1e-6, shares

groups = [("All adults", np.ones(len(df), bool))] + [(NAMES[k], seg == k) for k in NAMES]
for label, var, codes in FOOD:
    x = df[var + "_W164"]
    valid, yes = (x.notna() & (x != 99)).to_numpy(), x.isin(codes).to_numpy()
    for g, m in groups:
        rows.append(dict(segment=g, measure=label, pct=wpct(yes, valid & m, w), n=int((valid & m).sum())))
for label, var in MEDIA:
    x = df[var + "_W164"]
    valid, yes = x.isin([1, 2]).to_numpy(), (x == 1).to_numpy()
    for g, m in groups:
        rows.append(dict(segment=g, measure=label, pct=wpct(yes, valid & m, wsm), n=int((valid & m).sum())))

res = pd.DataFrame(rows)
tot = res[res.segment == "All adults"].set_index("measure")["pct"]
res["diff_vs_all"] = res.pct - res.measure.map(tot)
res.round(2).to_csv(OUT, index=False)

pd.set_option("display.width", 200, "display.max_rows", 500)
print(f"Kish design effect {deff:.3f} (social media weight {deff_sm:.3f})\n")
print(res[res.measure == "Share of adults"][["segment", "pct", "moe", "moe_within", "n"]].round(1).to_string(index=False))
traits = res[(res.segment != "All adults") & (res.measure != "Share of adults")
             & ~res.measure.str.startswith("Uses")]
for g in NAMES.values():
    t = traits[traits.segment == g].reindex(
        traits[traits.segment == g].diff_vs_all.abs().sort_values(ascending=False).index)
    print(f"\n{g}: top distinguishing food traits (pts vs all adults)")
    print(t.head(6)[["measure", "pct", "diff_vs_all"]].round(1).to_string(index=False))
print("\nAll food and media rows (segment % / all adults %):")
print(res[res.measure != "Share of adults"].pivot(index="measure", columns="segment", values="pct").round(1)
      .to_string())

# ---- Comparison with the build's outputs (read only after the numbers above were computed) ----
mine = res.set_index(["segment", "measure"])["pct"]
SIZES_MAP = {"share": "pct"}
PROFILE_MAP = {  # build label -> my measure
    "Diet very/extremely healthy": "Diet extremely/very healthy",
    "Cost very/extremely important": "Cost extremely/very important",
    "Convenience very/extremely important": "Convenience extremely/very important",
    "Taste extremely important": "Taste extremely important",
    "Health very/extremely important": "Health extremely/very important",
    "Home-cooked meal every day": "Home-cooked meal every day",
    "Restaurant weekly or more": "Eat at restaurant weekly or more",
    "Delivery/takeout weekly or more": "Delivery/takeout weekly or more",
    "Very/extremely confident what's healthy": "Extremely/very confident knowing what's healthy",
    "Easy to find healthy food nearby": "Healthy food very/somewhat easy to find nearby",
    "Food prices make eating healthy a lot harder": "Food prices make eating healthy a lot harder",
    "Uses Facebook": "Uses Facebook", "Uses YouTube": "Uses YouTube",
    "Uses X (formerly Twitter)": "Uses X", "Uses TikTok": "Uses TikTok",
}
sizes = pd.read_csv("outputs/segment_sizes.csv").set_index("segment")
mine_sz = res[res.measure == "Share of adults"].set_index("segment")
size_cmp = pd.DataFrame({"build_share": sizes.share, "my_share": mine_sz.pct,
                         "build_moe": sizes.moe, "my_moe": mine_sz.moe,
                         "build_n": sizes.n, "my_n": mine_sz.n})
size_cmp["share_diff"] = size_cmp.my_share - size_cmp.build_share
print("\n== Sizes vs outputs/segment_sizes.csv ==")
print(size_cmp.round(2).to_string())

prof = pd.read_csv("outputs/segment_profiles.csv")
prof = prof[prof.label.isin(PROFILE_MAP)].melt(id_vars="label", value_vars=["Total"] + list(NAMES.values()),
                                               var_name="segment", value_name="build")
prof["segment"] = prof.segment.replace({"Total": "All adults"})
prof["mine"] = [mine[(s, PROFILE_MAP[l])] for s, l in zip(prof.segment, prof.label)]
prof["diff"] = prof.mine - prof.build
print(f"\n== Profiles vs outputs/segment_profiles.csv: {len(prof)} cells, "
      f"max |diff| {prof['diff'].abs().max():.2f} pts ==")
print(prof.reindex(prof["diff"].abs().sort_values(ascending=False).index).head(8).round(2).to_string(index=False))

# Persona claims, transcribed from docs/personas/*.md: (segment, my measure, stated seg %, stated all %, stated gap class)
# gap class: clear = 10+ pts, lean = 5-9, avg = presented as close to average
C, H, T, D, F = ("Cost extremely/very important", "Health extremely/very important", "Taste extremely important",
                 "Diet extremely/very healthy", "Healthy food very/somewhat easy to find nearby")
V, K, P = ("Convenience extremely/very important", "Extremely/very confident knowing what's healthy",
           "Food prices make eating healthy a lot harder")
R, DT, HC = ("Eat at restaurant weekly or more", "Delivery/takeout weekly or more", "Home-cooked meal every day")
FB, YT, X, TT = "Uses Facebook", "Uses YouTube", "Uses X", "Uses TikTok"
CLAIMS = {
    "Easygoing diners-out": [(C, 28, 62, "clear"), (H, 25, 53, "clear"), (V, 29, 47, "clear"), (T, 19, 33, "clear"),
                             (P, 5, 32, "clear"), (D, 3, 21, "clear"), (F, 74, 65, "lean"), (K, 41, 49, "lean"),
                             (R, 48, 31, "clear"), (DT, 50, 37, "clear"), (HC, 35, 52, "clear"), (FB, 70, 71, "avg"),
                             (YT, 83, 84, "avg"), (X, 21, 21, "avg"), (TT, 30, 36, "lean")],
    "Everything-matters enthusiasts": [(C, 99, 62, "clear"), (T, 91, 33, "clear"), (H, 82, 53, "clear"),
                                       (V, 81, 47, "clear"), (K, 65, 49, "clear"), (P, 56, 32, "clear"),
                                       (HC, 65, 52, "clear"), (R, 23, 31, "lean"), (DT, 31, 37, "lean"),
                                       (TT, 47, 36, "clear"), (FB, 78, 71, "lean")],
    "Healthy home cooks": [(H, 91, 53, "clear"), (K, 83, 49, "clear"), (D, 64, 21, "clear"), (P, 11, 32, "clear"),
                           (C, 48, 62, "clear"), (V, 33, 47, "clear"), (F, 88, 65, "clear"), (HC, 82, 52, "clear"),
                           (DT, 20, 37, "clear"), (R, 25, 31, "lean"), (TT, 22, 36, "clear"), (FB, 63, 71, "lean"),
                           (YT, 80, 84, "avg")],
    "Squeezed home cooks": [(C, 93, 62, "clear"), (P, 63, 32, "clear"), (D, 2, 21, "clear"), (K, 30, 49, "clear"),
                            (F, 50, 65, "clear"), (H, 47, 53, "lean"), (HC, 53, 52, "avg"), (R, 20, 31, "clear"),
                            (DT, 31, 37, "lean"), (TT, 46, 36, "lean"), (FB, 75, 71, "avg"), (YT, 88, 84, "avg")],
    "Takeout regulars": [(H, 17, 53, "clear"), (K, 22, 49, "clear"), (F, 39, 65, "clear"), (D, 5, 21, "clear"),
                         (T, 44, 33, "clear"), ("Taste extremely/very important", 66, 83, "clear"),
                         (V, 60, 47, "clear"), (DT, 62, 37, "clear"), (R, 44, 31, "clear"),
                         (HC, 9, 52, "clear"), (TT, 50, 36, "clear"), (X, 28, 21, "lean"), (C, 55, 62, "lean")],
}


def gap_class(g):
    return "clear" if abs(g) >= 10 else "lean" if abs(g) >= 5 else "avg"


pc = pd.DataFrame([dict(segment=s, measure=m, stated=a, stated_all=b, stated_class=c,
                        mine=mine[(s, m)], mine_all=mine[("All adults", m)])
                   for s, cl in CLAIMS.items() for m, a, b, c in cl])
pc["diff"] = pc.mine - pc.stated
pc["diff_all"] = pc.mine_all - pc.stated_all
pc["my_class"] = (pc.mine - pc.mine_all).map(gap_class)
# "avg" in a persona is prose ("close to average"); a lean-sized gap stated as average is still a mismatch
pc["class_ok"] = pc.stated_class == pc.my_class
print(f"\n== Persona figures: {len(pc)} claims, max |diff| {pc['diff'].abs().max():.2f} (segment), "
      f"{pc['diff_all'].abs().max():.2f} (all adults) ==")
print(pc[(pc["diff"].abs() > 0.5) | (pc["diff_all"].abs() > 0.5) | ~pc.class_ok].round(1).to_string(index=False))

# Clear (10+ pt) traits in my numbers that a persona never mentions
print("\n== Clear traits (|gap| >= 10) not cited in the persona ==")
for s, cl in CLAIMS.items():
    cited = {m for m, *_ in cl}
    t = res[(res.segment == s) & (res["diff_vs_all"].abs() >= 10) & ~res.measure.isin(cited)
            & (res.measure != "Share of adults")]
    for _, r in t.iterrows():
        print(f"{s}: {r.measure} {r.pct:.1f}% ({r.diff_vs_all:+.1f})")

fails = (size_cmp.share_diff.abs() > 1).sum() + (prof["diff"].abs() > 1).sum() + (pc["diff"].abs() > 1).sum()
print(f"\nDifferences over 1 point: {fails}")
