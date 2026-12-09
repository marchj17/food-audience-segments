"""Phase 5 charts from the aggregated tables in outputs/ (run scripts/profiles.py first).

Run:  .venv/bin/python scripts/charts.py   -> outputs/charts/*.png
Colors match the explorer: single orange for magnitude; teal<->gray<->orange for difference (colorblind-safe pair).
Heatmap ends are capped at 75% color so dark cell text stays above 4.5:1 contrast.
"""
import os

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

INK, INK2, GRID, AXIS, ORANGE, TEAL = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#c45a00", "#008c84"
SOURCE = ("Source: Pew Research Center, American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025), U.S. adults, weighted. "
          "Analysis by John March.\nPew Research Center bears no responsibility for the analyses or interpretations "
          "of the data presented here.")
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "text.color": INK, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK, "axes.edgecolor": AXIS})
os.makedirs("outputs/charts", exist_ok=True)

sizes = pd.read_csv("outputs/segment_sizes.csv").sort_values("share")
wrap = lambda name: name.replace("Everything-matters ", "Everything-matters\n")
prof = pd.read_csv("outputs/segment_profiles.csv")
segs = [c for c in prof.columns if c not in ("section", "label", "Total")]


def finish(fig, path, title, subtitle):
    h = fig.get_figheight()  # place title/subtitle a fixed distance (in inches) from the top
    fig.text(0.01, 1 - 0.12 / h, title, ha="left", va="top", fontsize=13, fontweight="bold")
    fig.text(0.01, 1 - 0.42 / h, subtitle, ha="left", va="top", color=INK2, fontsize=10)
    fig.text(0.01, 0.01, SOURCE, ha="left", va="bottom", color=INK2, fontsize=7.5)
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    print("wrote", path)


# 1. Segment sizes with 95% margins of error
fig, ax = plt.subplots(figsize=(8, 4))
fig.subplots_adjust(left=0.24, right=0.95, top=0.8, bottom=0.2)
ax.barh(sizes.segment.map(wrap), sizes.share, color=ORANGE, height=0.55)
ax.errorbar(sizes.share, sizes.segment.map(wrap), xerr=sizes.moe, fmt="none", ecolor=INK, elinewidth=1, capsize=3)
for y, (v, m) in enumerate(zip(sizes.share, sizes.moe)):
    ax.text(v + m + 0.6, y, f"{v:.0f}%  (±{m:.1f})", va="center", color=INK)
ax.set_xlim(0, 35)
ax.xaxis.grid(True, color=GRID)
ax.set_axisbelow(True)
ax.tick_params(left=False)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.set_xlabel("Share of U.S. adults (%)")
finish(fig, "outputs/charts/segment_sizes.png", "Five food segments of U.S. adults",
       "Weighted share of adults, with 95% margin of error")

# 2. Trait heatmap: color = difference from all adults; number = segment %
traits = prof[prof.section.str.startswith("Food")].set_index("label")
diff = traits[segs].sub(traits.Total, axis=0)
cmap = LinearSegmentedColormap.from_list("div", ["#40a9a3", "#efefef", "#d38340"])  # 75% teal / gray / 75% orange
fig, ax = plt.subplots(figsize=(10, 6.2))
fig.subplots_adjust(left=0.36, right=0.98, top=0.82, bottom=0.13)
ax.imshow(diff.to_numpy(), cmap=cmap, norm=TwoSlopeNorm(0, -60, 60), aspect="auto")
for i, row in enumerate(traits.index):
    for j, s in enumerate(segs):
        ax.text(j, i, f"{traits.loc[row, s]:.0f}", ha="center", va="center", fontsize=9, color=INK)
ax.set_xticks(range(len(segs)), [s.replace(" ", "\n", 1) for s in segs], fontsize=9)
ax.xaxis.tick_top()
ax.set_yticks(range(len(traits)), [f"{r}  (all: {traits.loc[r, 'Total']:.0f}%)" for r in traits.index], fontsize=9)
ax.tick_params(length=0)
for sp in ax.spines.values():
    sp.set_visible(False)
ax.set_xticks([x - 0.5 for x in range(1, len(segs))], minor=True)
ax.set_yticks([y - 0.5 for y in range(1, len(traits))], minor=True)
ax.grid(which="minor", color="white", linewidth=2)
finish(fig, "outputs/charts/trait_heatmap.png", "What sets each segment apart",
       "Number = % of segment. Orange = above all adults, teal = below, gray = about the same.")

# 3. Platform use by segment (small multiples), dashed line = all adults
platforms = ["Uses Facebook", "Uses YouTube", "Uses TikTok", "Uses X (formerly Twitter)"]
media = prof.set_index("label").loc[platforms]
order = list(sizes.segment)[::-1]  # largest segment first, as in the sizes chart
fig, axes = plt.subplots(1, 4, figsize=(11, 4.4), sharey=True)
fig.subplots_adjust(left=0.17, right=0.98, top=0.72, bottom=0.2, wspace=0.12)
for ax, p in zip(axes, platforms):
    vals = media.loc[p, order]
    ax.barh([wrap(o) for o in order], vals, color=ORANGE, height=0.55)
    ax.axvline(media.loc[p, "Total"], color=INK, linestyle="--", linewidth=1)
    for y, v in enumerate(vals):
        ax.text(v + 2, y, f"{v:.0f}", va="center", fontsize=9,
                bbox=dict(facecolor="white", edgecolor="none", pad=1))  # keep label readable over the dashed line
    ax.set_title(f"{p.replace('Uses ', '')}\n(all adults {media.loc[p, 'Total']:.0f}%)", fontsize=10, loc="left")
    ax.set_xlim(0, 105)
    ax.tick_params(left=False)
    ax.xaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
axes[0].invert_yaxis()  # y is shared, so invert once (inverting per panel cancels out)
finish(fig, "outputs/charts/platform_use.png", "Where each segment is on social media",
       "% who ever use each platform (Pew's social media weight). Dashed line = all adults. Instagram was not asked "
       "in this wave.")

# 4. One scan chart per persona: biggest gaps from all adults, grouped like the persona page
GROUPS = [("Food", "Food attitudes and habits (used to form the segment)", 6, False),
          ("Demographics", "Who they are (not used to form the segment)", 4, False),
          ("Media", "Where to reach them (social media)", 3, True)]  # True = show top rows even if gaps are small
for s in segs:
    rows = []  # (group header or None, label, segment %, all adults %)
    for prefix, header, n, keep_small in GROUPS:
        g = prof[prof.section.str.startswith(prefix)].dropna(subset=[s])
        g = g[g.label.str.startswith("Uses ")] if prefix == "Media" else g
        g = g.assign(gap=g[s] - g.Total).reindex((g[s] - g.Total).abs().sort_values(ascending=False).index)
        g = (g if keep_small else g[g.gap.round().abs() >= 5]).head(n)  # biggest gap first
        rows.append((header, None, None, None))
        rows += [(None, lab.replace("Uses ", "").replace(" (Form 1 only)", "").replace(" (Form 2 only)", ""), v, t) for lab, v, t in zip(g.label, g[s], g.Total)]
    fig, ax = plt.subplots(figsize=(8, 0.34 * len(rows) + 1.9))
    fig.subplots_adjust(left=0.40, right=0.84, top=1 - 0.75 / fig.get_figheight(), bottom=0.75 / fig.get_figheight())
    for y, (header, label, v, t) in enumerate(rows):
        if header:
            ax.text(-0.53, y, header, transform=ax.get_yaxis_transform(), fontsize=9.5, fontweight="bold", va="center")
            continue
        gap = round(v - t)  # color by the rounded gap so color always matches the printed number
        c = ORANGE if gap >= 5 else TEAL if gap <= -5 else INK2
        ax.plot([t, v], [y, y], color=c, alpha=0.35, linewidth=3, solid_capstyle="round", zorder=1)
        ax.scatter(t, y, s=46, facecolor="white", edgecolor=INK2, linewidth=1.2, zorder=2)
        ax.scatter(v, y, s=60, color=c, edgecolor="white", linewidth=1.2, zorder=3)
        ax.text(-0.02, y, label, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=9)
        ax.text(1.02, y, f"{v:.0f}%  ({'+' if gap >= 0 else '−'}{abs(gap)} pts)", transform=ax.get_yaxis_transform(),
                va="center", fontsize=9, color=INK)
    ax.set_ylim(len(rows) - 0.5, -0.6)
    ax.set_xlim(0, 100)
    ax.set_yticks([])
    ax.xaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.set_xlabel("% of segment (filled dot) vs. all adults (hollow dot)")
    size = sizes.set_index("segment").loc[s]
    finish(fig, f"outputs/charts/persona_{s.lower().replace(' ', '-')}.png",
           f"{s}: {size.share:.0f}% of U.S. adults (±{size.moe:.1f})",
           "Biggest differences from all adults. Orange = 5+ points higher, teal = 5+ lower, gray = within 5.")
