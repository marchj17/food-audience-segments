# Validation log

Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025). Pew Research Center bears no
responsibility for the analyses or interpretations of the data presented here.

## Accuracy check 1: reproduce Pew's published numbers (passed 2026-12-07)

Script: `scripts/02_reproduce_pew.py` (fails loudly if any gap exceeds rounding). Structure checks are in
`scripts/01_load_check.py`: 5,123 respondents, unique QKEY, `WEIGHT_W164` sums to 5,123, core food items asked of all.

| Figure | Variable | Pew | Ours | Diff |
|---|---|---|---|---|
| Diet is somewhat healthy | DIETHLTHY | 59 | 59.3 | +0.3 |
| Cost extremely important | FOODCHOICE_a | 28 | 27.9 | -0.1 |
| Convenience very important | FOODCHOICE_b | 35 | 34.6 | -0.4 |
| Taste very important | FOODCHOICE_c | 50 | 49.7 | -0.3 |
| Health somewhat important | FOODCHOICE_d | 40 | 39.7 | -0.3 |
| Home-cooked meal every day | EATWHERE_a | 52 | 51.5 | -0.5 |
| Restaurant a few times a month | EATWHERE_b | 34 | 33.6 | -0.4 |
| Delivery/takeout never | EATWHERE_c | 10 | 9.5 | -0.5 |
| Somewhat confident knowing healthy foods | KNOWHLTHY | 42 | 41.8 | -0.2 |
| Very easy to find healthy food nearby | FINDHLTHY | 31 | 31.4 | +0.4 |
| Healthy food a lot more expensive | BUYHLTHY | 62 | 62.0 | +0.0 |
| Cost makes eating healthy a lot more difficult (asked if pricier) | BUYHLTHY2 | 35 | 34.8 | -0.2 |
| Doesn't use Facebook | SMUSE_a | 29 | 29.0 | -0.0 |
| Doesn't use TikTok | SMUSE_i | 63 | 63.2 | +0.2 |
| Uses Facebook several times a day (all adults) | SMFREQ_a | 37 | 37.4 | +0.4 |

Largest gap: 0.49 points (rounding).

**Weights decided by this check:**
- `WEIGHT_W164` for food items and everything else.
- `WEIGHT_W164_SOCIALMEDIA` for `SMUSE_*` and `SMFREQ_*`. Only this weight reproduces Pew's social media figures; the
  main weight gives 28.2% (not 29%) for "doesn't use Facebook" and 67.1% (not 63%) for "doesn't use TikTok."

**Missing-answer coding (per codebook):** `99` = "Don't know/Refused/Web blank" (not declared as SPSS missing, so it
must be handled explicitly). Blank (NaN) = not asked (skip logic, e.g. `BUYHLTHY2` only if healthy food got pricier;
`HEALTH_TALK1_*` asked of Form 1 only).

## Recoding of segmentation items (2026-12-07)

Script: `scripts/recode.py` (asserts that only `99`s become missing and that every flip is correct).

- 11 items: `diet_healthy`, `imp_cost`, `imp_convenience`, `imp_taste`, `imp_health`, `freq_home_cooked`,
  `freq_restaurant`, `freq_delivery`, `know_healthy`, `easy_find_healthy`, `price_pressure`.
- All flipped so higher = more (Pew codes 1 = "Extremely"/"Every day").
- `price_pressure` combines `BUYHLTHY` + follow-up `BUYHLTHY2` into one item everyone has: 1 not pricier, 2 pricier but
  not harder, 3 a little harder, 4 a lot harder. Weighted: 8.8 / 21.1 / 38.3 / 31.8%.
- Missing: 112 respondents (2.2% weighted) lack at least one item; 94 of the 106 with a core-item `99` miss only one.
  No one is dropped yet; how to handle them is decided with the clustering method (Phase 3).
- Known weak items: `imp_taste` (83% extremely/very important) separates little. Kept for now; the Phase 3 candidate
  solutions will show whether it adds anything.
- No respondent-level files are committed. `data/processed/` is git-ignored for any saved segment assignments.

## Phase 3: latent class analysis (2026-12-07)

Method: StepMix 3.0.0, `measurement="categorical_nan"` (keeps respondents with missing answers), fit with
`WEIGHT_W164`, 20 random starts, seed 42. Rare end categories (<3% weighted) merged into their neighbor first
(`scripts/lca.py` prints the merges). Caveat: StepMix's BIC/SABIC use the unweighted likelihood of a weighted fit,
so fit statistics are a guide, not proof.

### Fit by number of segments (`scripts/lca.py`)

| Segments | BIC | SABIC | Entropy | Smallest (weighted %) | Smallest (n) |
|---|---|---|---|---|---|
| 1 | 138,020 | 138,197 | — | 100.0 | 5,123 |
| 2 | 134,696 | 135,056 | 0.66 | 44.3 | 2,377 |
| 3 | 133,162 | 133,704 | 0.71 | 18.2 | 890 |
| 4 | 132,531 | 133,255 | 0.71 | 13.3 | 658 |
| 5 | 131,921 | 132,827 | 0.71 | 9.9 | 489 |
| 6 | 131,709 | **132,798** | 0.72 | 5.9 | 252 |
| 7 | 131,684 | 132,955 | 0.71 | 5.4 | 231 |

BIC flattens after 6; SABIC is lowest at 6. Entropy ~0.71 = segments overlap somewhat (not crisp).

### Split-half stability (`scripts/candidates.py`)

Fit separately on two random halves, both used to classify everyone; adjusted Rand index (ARI) between the two
(1 = identical, 0 = chance). 3 splits, 10 random starts per half.

| Segments | Split 1 | Split 2 | Split 3 | Mean |
|---|---|---|---|---|
| 4 | 0.40 | 0.77 | 0.34 | 0.51 (erratic) |
| 5 | 0.65 | 0.60 | 0.54 | **0.60** |
| 6 | 0.67 | 0.47 | 0.50 | 0.54 |

### 5-segment candidate profile (weighted % of each segment; full tables for 4 and 6 in `scripts/candidates.py` output)

| | Total | S0 | S1 | S2 | S3 | S4 |
|---|---|---|---|---|---|---|
| Weighted share % | 100 | 13 | 24 | 28 | 10 | 26 |
| Respondents (n) | 5,123 | 575 | 1,288 | 1,370 | 489 | 1,401 |
| Diet very/extremely healthy | 21 | 5 | 3 | 2 | 27 | 64 |
| Cost very/extremely important | 62 | 55 | 28 | 93 | 99 | 48 |
| Convenience very/extremely important | 47 | 60 | 29 | 56 | 81 | 33 |
| Taste extremely important | 33 | 44 | 19 | 26 | 91 | 25 |
| Health very/extremely important | 53 | 17 | 25 | 47 | 82 | 91 |
| Home-cooked meal every day | 52 | 9 | 35 | 53 | 65 | 82 |
| Restaurant weekly or more | 31 | 44 | 48 | 20 | 23 | 25 |
| Delivery/takeout weekly or more | 37 | 62 | 50 | 31 | 31 | 20 |
| Very/extremely confident what's healthy | 49 | 22 | 41 | 30 | 65 | 83 |
| Easy to find healthy food nearby | 65 | 39 | 74 | 50 | 62 | 88 |
| Food prices make eating healthy a lot harder | 32 | 36 | 5 | 63 | 56 | 11 |

### Decision: 5 segments (John, 2026-12-07)

### Per-segment stability, 5 segments (`scripts/segment_stability.py`)

5 random half-splits × 2 halves = 10 refits (10 random starts each). Each refit classifies everyone; each segment is
matched one-to-one to its closest full-sample segment and the membership overlap (Jaccard) recorded. Reading
(Hennig 2007): < 0.5 dissolved, 0.6–0.75 a real pattern, > 0.75 stable.

| Segment | Mean Jaccard | Lowest | Runs below 0.5 | Verdict |
|---|---|---|---|---|
| S4 Healthy home cooks | 0.89 | 0.84 | 0 of 10 | Stable |
| S1 Easygoing diners-out | 0.83 | 0.76 | 0 of 10 | Stable |
| S3 Everything-matters enthusiasts | 0.82 | 0.77 | 0 of 10 | Stable |
| S2 Squeezed home cooks | 0.80 | 0.59 | 0 of 10 | Stable |
| S0 Takeout regulars | 0.74 | 0.39 | 1 of 10 | Real pattern; least stable. Report with that caveat |

All five pass (none falls apart in most runs), so all five are reported.

## Phase 4: sizing, profiles and automated checks (2026-12-07)

Script: `scripts/profiles.py` → `docs/segment-profiles.md` (aggregated only). All checks are asserts; the script stops
if any fails.

**Automated checks (accuracy check 2), all passed:**
- `WEIGHT_W164` and `WEIGHT_W164_SOCIALMEDIA` each sum to 5,123.
- Kish design effect 1.26 reproduces Pew's published full-sample margin (±1.5), so segment margins use it.
- Segment shares add to 100.0%.
- Smallest segment: 489 respondents (minimum 150).
- Only Pew's `99` codes are missing in segmentation items.
- Profile bases follow Pew's toplines; ChatGPT use (Form 1 base) reproduces Pew's 34%.
- No profile cell rests on fewer than 150 respondents (0 suppressed).
- Refitting the 5-segment model reproduces every saved assignment. Mean probability of belonging to one's own segment:
  0.79–0.87.

**Sizes:** Healthy home cooks 25.6% (±1.3), Squeezed home cooks 27.8% (±1.4), Easygoing diners-out 23.7% (±1.3),
Takeout regulars 13.0% (±1.0), Everything-matters enthusiasts 9.9% (±0.9). Probability-weighted shares agree within
0.7 points.

**Answer-style finding:** Everything-matters enthusiasts pick "extremely often" on unrelated health-topic questions
about twice as often as everyone else (15% of answers vs. 8%). Part of this segment's "everything matters" profile is a
general habit of using the top of rating scales. Personas must say so and avoid over-reading its food intensity.

## Phase 5: persona number check

`scripts/check_personas.py` checks every percentage in `docs/segments.md` and `docs/personas/*.md` against `outputs/segment_profiles.csv`, `outputs/segment_sizes.csv` and the answer-style table:
- Paired claims ("X% ... (all adults: Y%)") must match one profile row on both numbers.
- Other percentages must appear in that segment's column or the Total column.
- Size lines must match share, margin and respondent count.
- Every file must carry the Pew attribution and disclaimer.

Result (2026-12-07): all 6 files pass. Test of the check: a planted wrong pair (91% with all adults 49%) and a wrong margin (±1.4) were both flagged, then reverted.
Limit: unpaired numbers are only checked for membership, so a right number on the wrong trait could slip through there. Phase 6 (independent recompute) covers this.

## Phase 7: number check extended to the case study and README (2026-12-08)

`scripts/check_personas.py` now also checks `docs/case-study.md` and `README.md`, with two stricter rules:
- A line that names a segment must use figures from that segment's column (not any column).
- A share written with its margin ("26% (±1.3)" or "26% | ±1.3") must match the named segment's size exactly.

Why: a planted wrong size in the README (19% for Healthy home cooks) first passed, because 19% equals an all-adults figure. With the size rule, planted wrong sizes in the README and `docs/segments.md` and a wrong trait figure in the case study were all flagged, then reverted.
Two case-study figures come from the fit table, not the profile tables (13.3% and 5.9%, the smallest segment at 4 and 6 segments). The script lists them with their source.

Reproducibility fix: `scripts/profiles.py` reads `data/processed/lca_k5_probs.npy`, but no script wrote it (it came from a one-off command in Phase 4). `scripts/candidates.py` now saves it.
