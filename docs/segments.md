# Five food segments of U.S. adults

These segments come from a latent class analysis of 11 food questions in Pew Research Center's American Trends Panel Wave 164 (Feb. 24 to Mar. 2, 2025). Demographics and media habits were not used to form the segments. They only describe them. Every percentage is weighted to represent U.S. adults. John March approved the segment names on 2026-12-07.

| Segment | Share of U.S. adults | 95% margin | Respondents | Defined by | Stability (average / worst run, 1 = perfect) |
|---|---|---|---|---|---|
| [Squeezed home cooks](personas/squeezed-home-cooks.md) | 28% | ±1.4 | 1,370 | Cost matters most; 63% say food prices make eating healthy a lot harder | 0.80 / 0.59 |
| [Healthy home cooks](personas/healthy-home-cooks.md) | 26% | ±1.3 | 1,401 | Health matters; 82% eat a home-cooked meal every day | 0.89 / 0.84 |
| [Easygoing diners-out](personas/easygoing-diners-out.md) | 24% | ±1.3 | 1,288 | Few food factors rated important; eat out and order in more | 0.83 / 0.76 |
| [Takeout regulars](personas/takeout-regulars.md) | 13% | ±1.0 | 575 | 62% get delivery or takeout weekly; only 9% eat home-cooked daily | 0.74 / 0.39 |
| [Everything-matters enthusiasts](personas/everything-matters-enthusiasts.md) | 10% | ±0.9 | 489 | Rate cost, taste, convenience and health all highly | 0.82 / 0.77 |

Stability comes from rerunning the model on 10 random halves of the sample (see `docs/validation.md`). Above 0.75 is stable. From 0.6 to 0.75 is a real but softer pattern. Below 0.5 means the segment fell apart in that run.

## The 11 food questions, by segment (weighted %)

| Trait | All adults | Healthy home cooks | Squeezed home cooks | Easygoing diners-out | Takeout regulars | Everything-matters enthusiasts |
|---|---|---|---|---|---|---|
| Diet very/extremely healthy | 21% | 64% | 2% | 3% | 5% | 27% |
| Cost very/extremely important | 62% | 48% | 93% | 28% | 55% | 99% |
| Convenience very/extremely important | 47% | 33% | 56% | 29% | 60% | 81% |
| Taste extremely important | 33% | 25% | 26% | 19% | 44% | 91% |
| Health very/extremely important | 53% | 91% | 47% | 25% | 17% | 82% |
| Home-cooked meal every day | 52% | 82% | 53% | 35% | 9% | 65% |
| Restaurant weekly or more | 31% | 25% | 20% | 48% | 44% | 23% |
| Delivery/takeout weekly or more | 37% | 20% | 31% | 50% | 62% | 31% |
| Very/extremely confident what's healthy | 49% | 83% | 30% | 41% | 22% | 65% |
| Easy to find healthy food nearby | 65% | 88% | 50% | 74% | 39% | 62% |
| Food prices make eating healthy a lot harder | 32% | 11% | 63% | 5% | 36% | 56% |

Full profiles (demographics, social media, lifestyle) are in `docs/segment-profiles.md`. Charts are in `outputs/charts/`.

## How to read the differences

- Figures within a segment have a margin of about ±3 points for the three large segments, and about ±5 points for Takeout regulars and Everything-matters enthusiasts. Questions asked of only half the sample (marked "Form 1/2 only") have margins about 1.4 times wider.
- A gap of 10 or more points from all adults counts as a clear difference. A gap of 5 to 9 points is a leaning, to treat with caution.

## Caveats a reader should know

1. Takeout regulars are the least stable segment. In 1 of 10 reruns on half the sample, it mostly fell apart (Jaccard 0.39). The pattern shows up in most runs, but its edges are soft.
2. Everything-matters enthusiasts partly reflect a way of answering. On four health-talk questions unrelated to food choices, they answered "extremely often" 15% of the time, against 8% for all adults. Some of their high ratings are likely a habit of picking the top of every scale.
3. Media data is thin. The public W164 file covers six social platforms (Facebook, YouTube, X, TikTok, Threads, Bluesky), how often people are online, and the device used to take the survey. Instagram was not asked in this wave (the questionnaire skips it). TV, streaming, podcasts and news sources aren't covered.
4. Segments overlap. Each person is placed in their most likely segment, but the model's average certainty (entropy) is about 0.71, so many people sit between two segments. Sizes computed from each person's probabilities agree with the counts here within 0.7 points.

---
Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24 to Mar. 2, 2025). Analysis by John March. Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here.
