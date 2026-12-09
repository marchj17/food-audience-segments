# Five food segments of U.S. adults

This project sorts U.S. adults into five groups by how they think about food and how they eat. Demographics such as age and income come afterward, to describe each group. Every group gets a size, a profile and a persona page written for marketers.

The data is Pew Research Center's American Trends Panel Wave 164, a survey fielded Feb. 24 to Mar. 2, 2025.

![Segment sizes](outputs/charts/segment_sizes.png)

| Segment | Share of U.S. adults |
|---|---|
| [Squeezed home cooks](docs/personas/squeezed-home-cooks.md) | 28% (±1.4) |
| [Healthy home cooks](docs/personas/healthy-home-cooks.md) | 26% (±1.3) |
| [Easygoing diners-out](docs/personas/easygoing-diners-out.md) | 24% (±1.3) |
| [Takeout regulars](docs/personas/takeout-regulars.md) | 13% (±1.0) |
| [Everything-matters enthusiasts](docs/personas/everything-matters-enthusiasts.md) | 10% (±0.9) |

## Start here
- [Case study](docs/case-study.md): the whole project in one read, including how the five segments were chosen and where the data falls short.
- [Segment explorer](https://marchj17.github.io/food-audience-segments/explorer/): an interactive page with charts, a heatmap and a 47-trait table. It opens in any browser and shows aggregated results only. The source is `explorer/index.html`.
- [Segment overview](docs/segments.md): sizes, defining traits and caveats.
- [Personas](docs/personas/): one page per segment.
- [Full profiles](docs/segment-profiles.md): demographics, social media and lifestyle.
- Checks: [validation](docs/validation.md) and the [independent check](docs/independent-check.md).

## How it was done
The segments come from 11 survey questions about food, such as how much cost matters and how often people order takeout. A latent class model (the StepMix package) found the groups. Five segments were chosen for statistical fit, stability when the model was rerun on half the sample, group size and usefulness.

Before any of that, 15 figures from Pew's own report were recomputed from the raw data. The largest difference was 0.49 points. Every figure here uses Pew's survey weights, so it describes U.S. adults and not just the people surveyed. No figure rests on fewer than 150 respondents.

## Reproduce it
The raw data is not in this repo. Pew's terms don't allow sharing it, so only aggregated results are published here.

1. Make a free Pew account, agree to Pew's terms and download ATP Wave 164 from pewresearch.org.
2. Unzip it into `data/raw/W164_Mar25/`. Keep Pew's file names (`ATP W164.sav` and the rest).
3. Set up Python:
   ```bash
   python3 -m venv .venv
   ```
   ```bash
   .venv/bin/pip install -r requirements.txt
   ```
4. Run the scripts below in order, from the project folder, as `.venv/bin/python scripts/<name>.py`. Each one stops with an error if one of its checks fails.

| Step | Script | What it does |
|---|---|---|
| 1 | `scripts/01_load_check.py` | Checks that the file loaded correctly |
| 2 | `scripts/02_reproduce_pew.py` | Recomputes 15 of Pew's published figures |
| 3 | `scripts/lca.py` | Compares models with 1 to 7 segments (takes several minutes) |
| 4 | `scripts/candidates.py` | Compares 4, 5 and 6 segments and saves each person's segment |
| 5 | `scripts/segment_stability.py` | Reruns the model on 10 random halves of the sample (slow) |
| 6 | `scripts/profiles.py` | Sizes and profiles the segments; writes `outputs/*.csv` |
| 7 | `scripts/charts.py` | Draws the three charts |
| 8 | `scripts/check_personas.py` | Checks every persona figure against the data |
| 9 | `scripts/independent_check.py` | Recomputes sizes and traits a second way, as a cross-check |
| 10 | `scripts/explorer.py` | Rebuilds `explorer/index.html` from the aggregated tables |

## Data and attribution
Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24 to Mar. 2, 2025). Analysis by John March. Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here.

This project is independent and is not affiliated with or endorsed by Pew Research Center. Persona names are labels for statistical segments, not real people.

## License
The code in this repo is under the [MIT License](LICENSE). The Pew data is not included and is not covered by this license. It stays under Pew Research Center's Terms and Conditions, so anyone reproducing the work downloads it from Pew themselves (see `docs/data-terms.md`).
