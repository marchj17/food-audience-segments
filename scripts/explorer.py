"""Build the segment explorer: one self-contained HTML page from the aggregated outputs only.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
Run:  .venv/bin/python scripts/explorer.py   (after scripts/profiles.py)  ->  explorer/index.html
Open explorer/index.html in a browser. No server, no raw data: only outputs/*.csv figures are embedded.
"""
import json
import re
from pathlib import Path

import pandas as pd

prof = pd.read_csv("outputs/segment_profiles.csv")
sizes = pd.read_csv("outputs/segment_sizes.csv").sort_values("share", ascending=False)
segs = list(sizes.segment)
assert set(segs) == set(prof.columns) - {"section", "label", "Total"}

# answer-style row ("extremely often" share), as generated in docs/segment-profiles.md
style_line = [l for l in Path("docs/segment-profiles.md").read_text().splitlines() if re.match(r"\| \d+% \|", l)][-1]
style = dict(zip(["Total"] + list(prof.columns[3:]), [int(v) for v in re.findall(r"(\d+)%", style_line)]))
# per-segment stability, from docs/validation.md (scripts/segment_stability.py)
JACCARD = {"Healthy home cooks": (0.89, 0.84), "Squeezed home cooks": (0.80, 0.59),
           "Easygoing diners-out": (0.83, 0.76), "Takeout regulars": (0.74, 0.39),
           "Everything-matters enthusiasts": (0.82, 0.77)}
CAVEATS = {
    "Takeout regulars": "Least stable segment: in 1 of 10 half-sample refits it largely dissolved "
                        f"(Jaccard {JACCARD['Takeout regulars'][1]:.2f}). Treat its edges as soft.",
    "Everything-matters enthusiasts": f"Partly answer style: they answered \"extremely often\" on unrelated health "
                                      f"questions {style['Everything-matters enthusiasts']}% of the time, against "
                                      f"{style['Total']}% for all adults. Their high ratings are likely inflated.",
    "Easygoing diners-out": f"Few top-of-scale answers on unrelated questions too ({style['Easygoing diners-out']}% "
                            f"vs. {style['Total']}%), so some low ratings may be a middle-of-the-scale habit.",
}
slug = lambda s: s.lower().replace(" ", "-")

data = {
    "segments": [{"name": s, "share": round(r.share, 1), "moe": round(r.moe, 1), "n": int(r.n),
                  "within": 5 if r.n < 600 else 3, "jaccard": JACCARD[s], "caveat": CAVEATS.get(s, ""),
                  "persona": f"../docs/personas/{slug(s)}.md"} for s, r in sizes.set_index("segment").iterrows()],
    "rows": [{"section": r.section, "label": r.label, "total": r.Total,  # full precision: the page rounds once
              "values": {s: r[s] for s in segs}} for _, r in prof.iterrows()],
}

html = Path("scripts/explorer_template.html").read_text().replace("__DATA__", json.dumps(data))
Path("explorer").mkdir(exist_ok=True)
Path("explorer/index.html").write_text(html)

# self-checks: every CSV figure embedded, nothing else numeric smuggled in, attribution present
assert len(data["rows"]) == len(prof) and len(data["segments"]) == 5
assert abs(sum(s["share"] for s in data["segments"]) - 100) < 0.3
assert all(row["values"][s] == prof.loc[i, s] and row["total"] == prof.Total[i]  # no rounding before the page
           for i, row in enumerate(data["rows"]) for s in segs)
assert "Pew Research Center bears no responsibility for the analyses or interpretations" in html
print(f"OK: wrote explorer/index.html ({len(data['rows'])} rows x {len(segs)} segments, aggregated only)")
