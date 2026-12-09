# Case study: five food segments of U.S. adults

*A segmentation of Pew Research Center's American Trends Panel Wave 164 (Feb. 24 to Mar. 2, 2025). Analysis by John March.*

## The problem

Food brands usually group people by age, income or household type. Those groups are easy to build and hard to use. Two 35-year-olds with the same income can shop, cook and eat in completely different ways.

This project groups U.S. adults by how they think about food and how they eat. Then it asks how big each group is and how a brand could reach it. Demographics and media habits come in only at the end, to describe the groups.

## Why this wave

Pew's American Trends Panel is a nationally representative panel of U.S. adults. Pew shares the answers of each respondent, with survey weights. I compared several recent waves on four tests: enough attitude and behavior questions to group people on, media habits for the profiles, sample size, and interest to a brand team (`docs/wave-comparison.md`).

I chose Wave 164, with 5,123 respondents. Its strengths and costs:

| Strength | Cost |
|---|---|
| 11 food questions asked of everyone: how healthy your diet is, how much cost, convenience, taste and health matter, how often you eat home-cooked, restaurant and delivery meals, confidence about what's healthy, access to healthy food, and whether prices make eating healthy harder | 11 questions is thin. It supports a handful of segments, not a dozen |
| Social media questions in the same survey, so no second dataset is needed | Only six platforms were asked. Instagram was not asked at all |
| Clear interest for grocery, packaged food, restaurants and delivery apps | Taste barely separates people: 83% of adults call it very or extremely important |
| Recent (early 2025) | The survey also asks political questions. I left them out |

## Method

1. Check the data against Pew first. Before grouping anyone, I recomputed 15 figures from Pew's own reports, using Pew's weights. The largest difference was 0.49 points, which is rounding. This also settled which weight to use. Food questions use the main weight. Platform questions use Pew's separate social media weight, the only one that matches Pew's social media figures.
2. Prepare the 11 questions. I flipped every scale so a higher number means "more." Two price questions were combined into one that everyone answered. Pew's "no answer" code counts as missing, as the codebook says.
3. Find the groups with latent class analysis. This method finds people who answer a set of questions in similar patterns. It fits survey answers, which are categories and not measurements, better than k-means does. I ran it with the StepMix package, with Pew's weights and 20 random starts. The model keeps people who skipped a question.
4. Describe the groups afterward. Each segment is described on demographics, social media and lifestyle questions that played no part in forming it. Every figure is weighted. No figure is reported if fewer than 150 respondents stand behind it.

## How the number of segments was chosen

I compared models with 1 to 7 segments. The three closest candidates:

| Segments | SABIC (lower = better fit) | Smallest segment | Split-half agreement (ARI, 1 = identical) |
|---|---|---|---|
| 4 | 133,255 | 13.3% | 0.51 (erratic: 0.34 to 0.77) |
| 5 | 132,827 | 9.9% | 0.60 |
| 6 | 132,798 | 5.9% | 0.54 |

Fit improves less and less after 5 segments and is best at 6, but 6 is barely better (a difference of 29). Five segments came out most alike when the model was rerun on random halves of the sample. At 6, the smallest segment shrinks to 5.9% of adults, which is harder for a brand to act on. The five segments also differ clearly on the traits a marketer cares about.

I chose 5 segments. Each one was then tested on its own: across 10 reruns on random halves, every segment held together in most runs.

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

The most useful finding for brands is that the two largest segments both cook at home, for opposite reasons. Healthy home cooks are driven by health and face few barriers. Squeezed home cooks care about health about as much as the average adult, but say prices get in the way. Treating "home cooks" as one target hides that split.

Each segment has a one-page persona for marketers: what they believe, how they behave, where to reach them, what to say and avoid, and why they matter. The "what to say" advice is labeled as interpretation, since the data doesn't test messages.

![Where each segment is on social media](../outputs/charts/platform_use.png)

## Validation

| Check | Result |
|---|---|
| Recompute 15 of Pew's published figures | Passed; largest difference 0.49 points |
| Automated checks: weights add up to the sample, shares add to 100%, every segment has more than 150 respondents, missing answers coded as the codebook says | Passed (the scripts stop on any failure) |
| Stability: 10 reruns on random halves | All 5 segments held; Takeout regulars is the weakest |
| Persona number check: every persona figure matches the data table | Passed. I tested it by planting wrong numbers, and it caught them |
| Independent recompute by a fresh Claude Code session that hadn't seen the build | Passed; largest difference 0.4 points. It also flagged two persona wordings, both fixed |

Full details: `docs/validation.md` and `docs/independent-check.md`.

## Limitations

- Takeout regulars is the least stable segment. In 1 of 10 reruns it mostly fell apart. The pattern shows up in most runs, but its edges are soft.
- Everything-matters enthusiasts partly reflect a way of answering. On unrelated health questions they answered "extremely often" 15% of the time, against 8% for everyone. Some of their high ratings come from a habit of picking the top of every scale.
- Segments overlap. The model's certainty about who belongs where (entropy) is about 0.71, so many people sit between two segments. Shares computed from each person's membership probabilities agree with the counts within 0.7 points.
- Media data is thin. The survey covers six social platforms, how often people are online, and the device they use. Instagram was not asked, and there is no TV, streaming, podcast or news data. "Where to reach them" is the weakest part of every persona.
- Fit statistics are approximate. StepMix computes them without the weights, even though the model uses them, so they guide the choice and don't prove it.
- Margins of error within segments are estimates. Pew publishes only the margin for the full sample, so segment margins use the same weighting adjustment that reproduces Pew's figure. A gap of 10 or more points from all adults counts as clear, and 5 to 9 points as a leaning. That is a rule of thumb, not a formal significance test.
- This is one survey at one moment: self-reported answers from early 2025, when food prices were high. The segments may shift as prices do.

## Data and attribution

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24 to Mar. 2, 2025). Analysis by John March. Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here.

Raw Pew data is not in this repository, in line with Pew's terms (`docs/data-terms.md`). Only aggregated, weighted results are published.
