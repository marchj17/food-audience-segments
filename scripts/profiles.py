"""Phase 4: size and profile the 5 food segments; run the brief's automated checks.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025). Pew Research Center bears no
responsibility for the analyses or interpretations of the data presented here.
Run:  .venv/bin/python scripts/profiles.py   (needs data/processed/lca_k5_*.npy)
Writes aggregated results only, to docs/segment-profiles.md.
"""
import numpy as np
import pandas as pd

from candidates import HIGH
from lca import prep

MIN_N = 150  # brief rule 6, set by John: never report a figure resting on fewer respondents
SEGMENTS = {  # names approved by John 2026-12-07
    4: "Healthy home cooks", 2: "Squeezed home cooks", 1: "Easygoing diners-out",
    0: "Takeout regulars", 3: "Everything-matters enthusiasts",
}
MAIN, SOCIAL = "WEIGHT_W164", "WEIGHT_W164_SOCIALMEDIA"

df, X, w, _ = prep()
cls = pd.Series(np.load("data/processed/lca_k5_classes.npy"), index=df.index)
probs = np.load("data/processed/lca_k5_probs.npy")
form1 = df["FORM_W164"] == 1
everyone = pd.Series(True, index=df.index)

# (section, label, base mask, hit mask, weight). Profile bases follow Pew's toplines: everyone asked, with
# "no answer" (99) counted in the base, as validated in scripts/02_reproduce_pew.py.
ROWS = [("Food attitudes & behaviors (segmentation items)", label, df[item].notna(), df[item].isin(lv), MAIN)
        for item, (lv, label) in HIGH.items()]
# second cuts cited by the Takeout regulars persona; own section so the trait heatmap ignores them
ROWS += [("Extra cuts (not segmentation items)", "Taste very/extremely important", df.imp_taste.notna(),
          df.imp_taste.isin([4, 5]), MAIN),
         ("Extra cuts (not segmentation items)", "Diet not too/not at all healthy", df.diet_healthy.notna(),
          df.diet_healthy.isin([1, 2]), MAIN)]
ROWS += [
    ("Demographics", "Ages 18-29", everyone, df.F_AGECAT == 1, MAIN),
    ("Demographics", "Ages 30-49", everyone, df.F_AGECAT == 2, MAIN),
    ("Demographics", "Ages 50-64", everyone, df.F_AGECAT == 3, MAIN),
    ("Demographics", "Ages 65+", everyone, df.F_AGECAT == 4, MAIN),
    ("Demographics", "Women", everyone, df.F_GENDER == 2, MAIN),
    ("Demographics", "College graduate+", everyone, df.F_EDUCCAT == 1, MAIN),
    ("Demographics", "H.S. graduate or less", everyone, df.F_EDUCCAT == 3, MAIN),
    ("Demographics", "Lower income", everyone, df.F_INC_TIER2 == 1, MAIN),
    ("Demographics", "Upper income", everyone, df.F_INC_TIER2 == 3, MAIN),
    ("Demographics", "White, non-Hispanic", everyone, df.F_RACETHNMOD == 1, MAIN),
    ("Demographics", "Black, non-Hispanic", everyone, df.F_RACETHNMOD == 2, MAIN),
    ("Demographics", "Hispanic", everyone, df.F_RACETHNMOD == 3, MAIN),
    ("Demographics", "Asian, non-Hispanic", everyone, df.F_RACETHNMOD == 5, MAIN),
    ("Demographics", "Urban", everyone, df.F_USR_SELFID == 1, MAIN),
    ("Demographics", "Suburban", everyone, df.F_USR_SELFID == 2, MAIN),
    ("Demographics", "Rural", everyone, df.F_USR_SELFID == 3, MAIN),
    ("Demographics", "Married or living with a partner", everyone, df.F_MARITAL.isin([1, 2]), MAIN),
    ("Demographics", "Works full time", everyone, df.EMPLSIT_W164 == 1, MAIN),
    ("Demographics", "Retired", everyone, df.EMPLSIT_W164 == 5, MAIN),
    ("Media & tech", "Uses Facebook", df.SMUSE_a_W164.notna(), df.SMUSE_a_W164 == 1, SOCIAL),
    ("Media & tech", "Uses YouTube", df.SMUSE_b_W164.notna(), df.SMUSE_b_W164 == 1, SOCIAL),
    ("Media & tech", "Uses X (formerly Twitter)", df.SMUSE_c_W164.notna(), df.SMUSE_c_W164 == 1, SOCIAL),
    ("Media & tech", "Uses TikTok", df.SMUSE_i_W164.notna(), df.SMUSE_i_W164 == 1, SOCIAL),
    ("Media & tech", "Uses Threads (Form 1 only)", df.SMUSE_o_W164.notna(), df.SMUSE_o_W164 == 1, SOCIAL),
    ("Media & tech", "Uses Bluesky (Form 2 only)", df.SMUSE_p_W164.notna(), df.SMUSE_p_W164 == 1, SOCIAL),
    ("Media & tech", "Facebook several times a day", everyone, df.SMFREQ_a_W164 == 1, SOCIAL),
    ("Media & tech", "YouTube several times a day", everyone, df.SMFREQ_b_W164 == 1, SOCIAL),
    ("Media & tech", "TikTok several times a day", everyone, df.SMFREQ_i_W164 == 1, SOCIAL),
    ("Media & tech", "Online almost constantly", everyone, df.F_INTFREQ == 1, MAIN),
    ("Media & tech", "Took this survey on a phone", everyone, df.DEVICE_TYPE_W164 == 1, MAIN),
    ("Media & tech", "Has used ChatGPT (Form 1 only)", form1, df.GPTUSE_W164 == 1, MAIN),
    ("Lifestyle", "Drinks alcohol a few times a week or more (ages 21+)", df.USEALC_W164.notna(),
     df.USEALC_W164.isin([1, 2]), MAIN),
    ("Lifestyle", "Hears about Ozempic/Wegovy extremely/very often (Form 1 only)", df.HEALTH_TALK1_a_W164.notna(),
     df.HEALTH_TALK1_a_W164.isin([1, 2]), MAIN),
    ("Lifestyle", "Hears about sleep habits extremely/very often (Form 2 only)", df.HEALTH_TALK1_h_W164.notna(),
     df.HEALTH_TALK1_h_W164.isin([1, 2]), MAIN),
]


def pct(base, hit, wt):
    """Weighted % and unweighted base n; None if the base is below MIN_N."""
    n = int(base.sum())
    return (df.loc[base & hit, wt].sum() / df.loc[base, wt].sum() * 100 if n >= MIN_N else None), n


# ---------- automated checks (brief: accuracy checks, item 2) ----------
assert abs(w.sum() - len(df)) < 0.5, "main weight should sum to the sample size"
assert abs(df[SOCIAL].sum() - len(df)) < 0.5, "social media weight should sum to the sample size"
deff = len(w) * (w ** 2).sum() / w.sum() ** 2  # Kish; reproduces Pew's published full-sample MOE of +/-1.5
assert round(1.96 * np.sqrt(deff * 0.25 / len(w)) * 100, 1) in (1.5, 1.6)
share = w.groupby(cls).sum() / w.sum() * 100
assert abs(share.sum() - 100) < 1e-9, "segment shares must add to 100%"
nseg = cls.value_counts()
assert nseg.min() >= MIN_N, f"a segment has fewer than {MIN_N} respondents"
assert (df[list(HIGH)].isna().sum() == (X.isna().sum())).all(), "only Pew's 99 codes may be missing"
gpt = pct(form1, df.GPTUSE_W164 == 1, MAIN)[0]
assert round(gpt) == 34, gpt  # Pew short read, June 2025: 34% of U.S. adults have used ChatGPT

# ---------- sizing ----------
order = list(SEGMENTS)
size_rows, size_csv = [], []
for s in order:
    p, n = share[s] / 100, nseg[s]
    moe = 1.96 * np.sqrt(deff * p * (1 - p) / len(df)) * 100
    post = (w.to_numpy() * probs[:, s]).sum() / w.sum() * 100
    size_rows.append(f"| {SEGMENTS[s]} | {share[s]:.1f}% | ±{moe:.1f} | {share[s] - moe:.1f} to {share[s] + moe:.1f}% "
                     f"| {post:.1f}% | {n:,} |")
    size_csv.append(dict(segment=SEGMENTS[s], share=round(share[s], 4), moe=round(moe, 4), n=int(n)))

# ---------- profiles ----------
cols = ["Total"] + [SEGMENTS[s] for s in order]
table, diffs, suppressed, prof_csv = [], {s: [] for s in order}, 0, []
section = None
for sec, label, base, hit, wt in ROWS:
    tot, _ = pct(base, hit, wt)
    cells = [tot]
    for s in order:
        v, n = pct(base & (cls == s), hit, wt)
        suppressed += v is None
        cells.append(v)
        if v is not None and tot is not None and sec != "Demographics":  # segments are defined by attitudes/behaviors
            diffs[s].append((v - tot, label, v, tot))
    if sec != section:
        table.append(f"| **{sec}** |" + " |" * len(cols))
        section = sec
    table.append(f"| {label} | " + " | ".join("n/a" if c is None else f"{c:.0f}" for c in cells) + " |")
    prof_csv.append(dict(section=sec, label=label, **{c: (None if v is None else round(v, 4)) for c, v in zip(cols, cells)}))

# ---------- response-style check: share of "extremely often" answers on 4 unrelated health-topic items ----------
ht = df[[f"HEALTH_TALK1_{l}_W164" for l in "abcdefgh"]]
answered = ht.notna() & (ht != 99)
extreme_rate = (ht == 1).sum(axis=1) / answered.sum(axis=1).replace(0, np.nan)
style = {"Total": np.average(extreme_rate.dropna(), weights=w[extreme_rate.notna()])}
for s in order:
    m = extreme_rate.notna() & (cls == s)
    style[SEGMENTS[s]] = np.average(extreme_rate[m], weights=w[m])

# ---------- write ----------
out = [
    "# Segment profiles (Phase 4, generated by `scripts/profiles.py`)", "",
    "Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24 to Mar. 2, 2025). Pew Research Center bears no "
    "responsibility for the analyses or interpretations of the data presented here.", "",
    "## Sizes (weighted share of U.S. adults)", "",
    f"Margin of error at 95% confidence, using Pew's approach: sampling error adjusted for weighting (Kish design "
    f"effect {deff:.2f}, which gives Pew's published ±1.5 for the full sample). The probability-weighted share adds up "
    "each person's chance of belonging to the segment. When it is close to the share, people the model is unsure "
    "about don't change the size much.", "",
    "| Segment | Share | Margin | Range | Probability-weighted share | Respondents (n) |", "|---|---|---|---|---|---|",
    *size_rows, f"| **Total** | {share.sum():.1f}% | | | | {len(df):,} |", "",
    "## Profiles (weighted % of each segment)", "",
    f"n/a = fewer than {MIN_N} respondents were asked, so the figure isn't reported. Social media figures use Pew's "
    "social media weight. Margin of error for a 50% figure within each segment (for questions asked of everyone; "
    "about 1.4 times larger for questions asked of only one form): " + "; ".join(f"{SEGMENTS[s]} ±{1.96 * np.sqrt(deff * 0.25 / nseg[s]) * 100:.0f}" for s in order)
    + f"; all adults ±{1.96 * np.sqrt(deff * 0.25 / len(df)) * 100:.1f} points.", "",
    "| | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|", *table, "",
    "## What sets each segment apart most (food attitudes and behaviors; points vs. all adults)", "",
]
for s in order:
    top = sorted(diffs[s], key=lambda d: -abs(d[0]))[:6]
    out.append(f"**{SEGMENTS[s]}:** " + "; ".join(f"{lab} {v:.0f}% vs {t:.0f}% ({d:+.0f})" for d, lab, v, t in top))
    out.append("")
out += ["## Answer-style check", "",
        "For each person, the share of their answers to 4 health-topic questions (unrelated to food choices) that "
        "were \"extremely often,\" averaged with weights for each segment. A high value points to a habit of picking "
        "the top of every scale.", "",
        "| " + " | ".join(style) + " |", "|---" * len(style) + "|",
        "| " + " | ".join(f"{v * 100:.0f}%" for v in style.values()) + " |", ""]
open("docs/segment-profiles.md", "w").write("\n".join(out))
# Aggregated tables for charts and the persona number check (no respondent-level data)
pd.DataFrame(size_csv).to_csv("outputs/segment_sizes.csv", index=False)
pd.DataFrame(prof_csv).to_csv("outputs/segment_profiles.csv", index=False)
print(f"OK: checks passed; {len(ROWS)} profile rows, {suppressed} cells suppressed (<{MIN_N}); "
      "wrote docs/segment-profiles.md")
