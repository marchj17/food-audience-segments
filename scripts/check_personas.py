"""Check every number in docs/segments.md and docs/personas/*.md against the aggregated outputs.

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24-Mar. 2, 2025).
Rules:
  - "X% ... (all adults: Y%)" on a line: some profile row must have segment = X and Total = Y (rounded).
  - Any other "N%": must be a value in that segment's column, the Total column, its size, or the answer-style table.
  - Size line: share, margin and respondent count must match outputs/segment_sizes.csv.
  - Every file carries Pew attribution and the no-responsibility disclaimer.
Run:  .venv/bin/python scripts/check_personas.py   (after scripts/profiles.py)
"""
import re
from pathlib import Path

import pandas as pd

prof = pd.read_csv("outputs/segment_profiles.csv")
sizes = pd.read_csv("outputs/segment_sizes.csv").set_index("segment")
segs = list(sizes.index)
DISCLAIMER = "Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here."

# answer-style row ("extremely often" share) from the generated profile doc
style_line = [l for l in Path("docs/segment-profiles.md").read_text().splitlines() if re.match(r"\| \d+% \|", l)][-1]
style = dict(zip(["Total"] + segs, [int(v) for v in re.findall(r"(\d+)%", style_line)]))

near = lambda n, values: any(abs(n - v) <= 0.5 for v in values)
PCT = re.compile(r"(\d+(?:\.\d+)?)%")
ALL = re.compile(r"\(all adults: ([^)]*)\)")


def check_file(path, cols):
    """cols: the segment columns this file may cite (one for a persona, all for the overview)."""
    errors, text = [], path.read_text()
    if "Pew Research Center, American Trends Panel Wave 164" not in text or DISCLAIMER not in text:
        errors.append("missing Pew attribution or disclaimer")
    seg_vals = [v for c in cols for v in prof[c]] + [sizes.share[c] for c in cols] + [style[c] for c in cols]
    tot_vals = list(prof.Total) + [style["Total"], 100]
    for i, line in enumerate(text.splitlines(), 1):
        line = line.replace("95% margin", "")
        totals = [float(x) for g in ALL.findall(line) for x in PCT.findall(g)]
        nums = [float(x) for x in PCT.findall(ALL.sub("", line))]
        if totals and len(nums) == len(totals):  # paired claims: segment X% with all adults Y% on the same row
            for x, y in zip(nums, totals):
                if not any(((prof[c] - x).abs().le(0.5) & (prof.Total - y).abs().le(0.5)).any() for c in cols):
                    errors.append(f"line {i}: no row with segment {x:g}% and all adults {y:g}%")
        else:
            for x in nums:
                if not near(x, seg_vals + tot_vals):
                    errors.append(f"line {i}: {x:g}% not found in the data")
            for y in totals:
                if not near(y, tot_vals):
                    errors.append(f"line {i}: all adults {y:g}% not found")
    return errors


problems = {}
for f in sorted(Path("docs/personas").glob("*.md")):
    seg = f.read_text().splitlines()[0].lstrip("# ").strip()
    assert seg in segs, f"{f}: title '{seg}' is not a segment name"
    errs = check_file(f, [seg])
    head = f.read_text().splitlines()[2]
    m = re.search(r"\*\*(\d+)% of U\.S\. adults\*\* \(±(\d\.\d) points.*?([\d,]+) respondents", head)
    if not m or (int(m[1]), float(m[2]), int(m[3].replace(",", ""))) != (
            round(sizes.share[seg]), round(sizes.moe[seg], 1), sizes.n[seg]):
        errs.append(f"size line does not match outputs/segment_sizes.csv: {head[:80]}")
    problems[f.name] = errs
problems["segments.md"] = check_file(Path("docs/segments.md"), segs)

n_files = len(problems)
assert n_files == 6, f"expected 5 personas + segments.md, found {n_files}"
for name, errs in problems.items():
    print(("OK   " if not errs else "FAIL ") + name)
    for e in errs:
        print("     " + e)
assert not any(problems.values()), "persona numbers do not match the data"
print("OK: every percentage traces to outputs/segment_profiles.csv, segment_sizes.csv or the answer-style table")
