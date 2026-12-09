# Five food segments of U.S. adults

An audience segmentation built from Pew Research Center's American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025). U.S. adults are grouped by how they think about and handle food, not by demographics. Each segment is then sized, profiled and turned into a persona a marketer can use.

![Segment sizes](outputs/charts/segment_sizes.png)

| Segment | Share of U.S. adults |
|---|---|
| [Squeezed home cooks](docs/personas/squeezed-home-cooks.md) | 28% (±1.4) |
| [Healthy home cooks](docs/personas/healthy-home-cooks.md) | 26% (±1.3) |
| [Easygoing diners-out](docs/personas/easygoing-diners-out.md) | 24% (±1.3) |
| [Takeout regulars](docs/personas/takeout-regulars.md) | 13% (±1.0) |
| [Everything-matters enthusiasts](docs/personas/everything-matters-enthusiasts.md) | 10% (±0.9) |

## Start here
- **[Case study](docs/case-study.md):** the problem, method, how the number of segments was chosen, validation and limitations.
- **[Segment explorer](explorer/index.html):** download the repo and open `explorer/index.html` in a browser. It has five linked views: a 100-square size grid, an animated chart of each segment's gaps from all adults, one trait compared across segments, a clickable heatmap of the food questions, and the full 47-trait table. It shows aggregated results only.
- **[Segment overview](docs/segments.md):** sizes, defining traits and caveats.
- **Personas:** one page per segment in [`docs/personas/`](docs/personas/).
- **Full profiles:** [`docs/segment-profiles.md`](docs/segment-profiles.md) covers demographics, social media and lifestyle.
- **Validation:** [`docs/validation.md`](docs/validation.md) and [`docs/independent-check.md`](docs/independent-check.md).

## Method in brief
Latent class analysis (StepMix) on 11 weighted food attitude and behavior questions, with 5 segments chosen on fit, split-half stability, segment size and usefulness. Before segmenting, 15 of Pew's published figures were reproduced from the raw data (largest gap 0.49 points). Every reported figure uses Pew's survey weights, and no figure rests on fewer than 150 respondents.

## Reproduce it
The raw data is not in this repository. Pew's terms don't allow republishing it, and this project's rule is to publish aggregated results only.

1. Create a free Pew account and download ATP Wave 164 from pewresearch.org, agreeing to Pew's terms.
2. Unzip it into `data/raw/W164_Mar25/`, keeping Pew's file names (`ATP W164.sav` and the rest).
3. Set up Python:
   ```bash
   python3 -m venv .venv
   ```
   ```bash
   .venv/bin/pip install -r requirements.txt
   ```
4. Run the scripts in this order:

| Step | Script | What it does |
|---|---|---|
| 1 | `scripts/01_load_check.py` | Checks the file loaded correctly |
| 2 | `scripts/02_reproduce_pew.py` | Recomputes 15 of Pew's published figures |
| 3 | `scripts/lca.py` | Compares models with 1–7 segments (slow: several minutes) |
| 4 | `scripts/candidates.py` | Profiles 4, 5 and 6 segments and saves the assignments |
| 5 | `scripts/segment_stability.py` | Tests each of the 5 segments on 10 half-sample refits (slow) |
| 6 | `scripts/profiles.py` | Sizes and profiles the segments; writes `outputs/*.csv` |
| 7 | `scripts/charts.py` | Draws the three charts |
| 8 | `scripts/check_personas.py` | Checks every persona figure against the data |
| 9 | `scripts/independent_check.py` | Independent recompute of sizes and traits |
| 10 | `scripts/explorer.py` | Rebuilds `explorer/index.html` from the aggregated tables |

Run each one from the project folder as `.venv/bin/python scripts/<name>.py`. Every script stops with an error if one of its checks fails.

## Data and attribution
Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025). Analysis by John March. Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here.

This project is independent and is not affiliated with or endorsed by Pew Research Center. Persona names are labels for statistical segments, not real people.
