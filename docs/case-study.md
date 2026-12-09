# Case study: five food segments of U.S. adults

*A segmentation of Pew Research Center's American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025). Analysis by John March.*

## The problem

Food brands usually segment people by age, income or household type. Those groups are easy to build and hard to act on, because two 35-year-olds with the same income can shop, cook and eat in completely different ways.

This project asks a different question: **if you group U.S. adults by how they think about and handle food, what groups emerge, how big are they, and how would a brand reach each one?** Demographics and media habits come in only afterward, to describe the groups.

## Why this wave

Pew's American Trends Panel is a nationally representative panel of U.S. adults, and Pew publishes respondent-level data with survey weights. Several recent waves were compared on four tests: enough attitude and behavior questions to segment on, media habits for the profiles, sample size, and relevance to a brand team (`docs/wave-comparison.md`).

Wave 164 (5,123 respondents) was chosen. What it offers and what it costs:

| Strength | Cost |
|---|---|
| 11 food attitude and behavior questions asked of everyone: how healthy your diet is, how much cost, convenience, taste and health matter, how often you eat home-cooked, restaurant and delivery meals, confidence about what's healthy, access to healthy food, and whether prices make eating healthy harder | 11 questions is thin. It supports a handful of segments, not a dozen |
| Social media use and frequency in the same survey, so no data join is needed | Only six platforms were asked. Instagram was not asked at all |
| Clear commercial relevance for grocery, packaged food, restaurants and delivery apps | Taste barely separates people: 83% of adults call it very or extremely important |
| Recent (early 2025) | The same survey includes political questions, which were kept out of the analysis |

## Method

1. **Reproduce Pew first.** Before any segmentation, 15 figures from Pew's own reports were recomputed from the raw data with Pew's weights. The largest gap was 0.49 points, which is rounding. This also settled which weight to use: the main weight for food questions, and Pew's separate social media weight for platform questions (only that weight reproduces Pew's social media figures).
2. **Prepare the 11 questions.** Every scale was flipped so higher means "more." Two price questions were combined into one that everyone answered. Pew's "no answer" code was treated as missing, as the codebook specifies.
3. **Latent class analysis.** This method finds groups of people who answer a set of questions in similar patterns. It suits survey answers, which are categories rather than measurements, better than k-means does. It was run with StepMix, using Pew's weights, 20 random starts and a model that keeps respondents who skipped a question.
4. **Profile afterward.** Each segment was described on demographics, social media and lifestyle questions that played no part in forming it. Every figure is weighted. No figure is reported if fewer than 150 respondents stand behind it.

## How the number of segments was chosen

Models with 1 to 7 segments were compared on four kinds of evidence:

| Segments | SABIC (lower = better fit) | Smallest segment | Split-half agreement (ARI) |
|---|---|---|---|
| 4 | 133,255 | 13.3% | 0.51 (erratic: 0.34 to 0.77) |
| **5** | **132,827** | **9.9%** | **0.60** |
| 6 | 132,798 | 5.9% | 0.54 |

- **Fit:** improvement flattens after 5 and bottoms out at 6, but 6 is barely better (a difference of 29).
- **Stability:** 5 segments reproduced best when the model was refit on random halves of the sample.
- **Size:** at 6, the smallest segment shrinks to 5.9% of adults, a harder audience for a brand to act on.
- **Usefulness:** the five segments are distinct on the traits a marketer cares about.

John chose **5 segments**. Each segment was then tested on its own: across 10 refits on random halves, every one held together in most runs.

## The five segments

![Segment sizes](../outputs/charts/segment_sizes.png)

| Segment | Share of adults | What defines them |
|---|---|---|
| [Squeezed home cooks](personas/squeezed-home-cooks.md) | 28% (±1.4) | 93% say cost is very or extremely important, and 63% say food prices make eating healthy a lot harder |
| [Healthy home cooks](personas/healthy-home-cooks.md) | 26% (±1.3) | 91% rate health very or extremely important; 82% eat a home-cooked meal every day |
| [Easygoing diners-out](personas/easygoing-diners-out.md) | 24% (±1.3) | Rate few food factors as important; 48% eat at a restaurant weekly |
| [Takeout regulars](personas/takeout-regulars.md) | 13% (±1.0) | 62% get delivery or takeout weekly; only 9% eat home-cooked daily; 78% call their own diet not too or not at all healthy |
| [Everything-matters enthusiasts](personas/everything-matters-enthusiasts.md) | 10% (±0.9) | Rate cost, taste, convenience and health all highly |

![What sets each segment apart](../outputs/charts/trait_heatmap.png)

**The biggest finding for brands:** the two largest segments both cook at home, but for opposite reasons. Healthy home cooks are driven by health and face few barriers. Squeezed home cooks care about health about as much as the average adult but say prices get in the way. "Home cooks" as a single target hides that split.

Each segment has a one-page persona written for a marketer: what they believe, how they behave, where to reach them, what to say and avoid, and why they matter. The "what to say" advice is labeled as interpretation, not data.

![Where each segment is on social media](../outputs/charts/platform_use.png)

## Validation

| Check | Result |
|---|---|
| Reproduce 15 of Pew's published figures | Passed; largest gap 0.49 points |
| Automated checks: weights sum to the sample, shares add to 100%, every segment above 150 respondents, missing answers coded per the codebook | Passed (the scripts stop on any failure) |
| Stability: 10 refits on random halves | All 5 segments held; Takeout regulars is the softest |
| Persona number check: every persona figure matches the data table | Passed; tested by planting wrong numbers, which it caught |
| Independent recompute by a fresh session that hadn't seen the build | Passed; largest difference 0.4 points. It also flagged two persona wordings, both fixed |

Full details: `docs/validation.md` and `docs/independent-check.md`.

## Limitations

- **Takeout regulars is the least stable segment.** In 1 of 10 refits it largely dissolved. The pattern is real in most runs, but its edges are soft.
- **Everything-matters enthusiasts partly reflect answer style.** On unrelated health questions they answered "extremely often" 15% of the time, against 8% for everyone. Some of their high ratings are a habit of using the top of every scale.
- **Segments overlap.** Assignment certainty (entropy) is about 0.71, so many people sit between two segments. Shares were also computed from membership probabilities, and they agree with the counts within 0.7 points.
- **Media data is thin.** Six social platforms, how often people are online, and the device used. Instagram was not asked in this wave, and there is no TV, streaming, podcast or news-source data. "Where to reach them" is the weakest part of every persona.
- **Fit statistics are approximate.** The software computes them from an unweighted likelihood of a weighted model, so they guide the choice rather than prove it.
- **Margins within segments are approximations.** Pew publishes only the full-sample margin, so segment margins use the same weighting adjustment that reproduces it. A gap of 10 or more points from all adults is treated as clear and 5–9 points as a leaning: a rule of thumb, not a formal significance test.
- **One survey, one moment.** These are self-reported answers from early 2025, at a time of high food prices. The segments may shift as prices do.

## Data and attribution

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025). Analysis by John March. Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here.

Raw Pew data is not included in this repository, in line with Pew's terms (`docs/data-terms.md`). Only aggregated, weighted results are published.
