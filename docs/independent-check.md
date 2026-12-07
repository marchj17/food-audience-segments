# Independent numbers check (accuracy check 4)

**Result: PASS for all 5 segments.** The first run found two interpretation flags in the personas (Squeezed home cooks, Takeout regulars). Both were fixed on 2026-12-07 and rechecked (see section 5).

A fresh session recomputed segment sizes, food traits and platform use from the raw W164 file and the saved assignments (`data/processed/lca_k5_classes.npy`). It did not read the build scripts or `docs/validation.md` before computing. Script: `scripts/independent_check.py`. Aggregated output: `outputs/independent_check.csv`. Run on 2026-12-07.

## How the numbers were computed (decided from Pew's readme, codebook and methodology)
- **Weights.** `WEIGHT_W164` for sizes and food items. `WEIGHT_W164_SOCIALMEDIA` for Facebook, YouTube, X and TikTok use, as the readme instructs for SMUSE items. Both weights sum to 5,123.
- **Missing values.** Code 99 (don't know / refused / web blank) is dropped from the base. The .sav does not mark it as missing, so the script removes it explicitly.
- **Food prices item.** BUYHLTHY2 was asked only of people who said healthy food got more expensive (BUYHLTHY 1–2). Everyone else is counted as "not harder," so the percentage is of all adults.
- **Margins of error.** I used Pew's approach: the simple-random-sample error times the design effect from weighting (Kish design effect = 1.262). This reproduces Pew's published ±1.5 for the full sample. With the social media weight (design effect 1.295) it reproduces Pew's ±1.6. A segment's share uses its own proportion p: 1.96 × √(deff × p(1−p) / 5,123). The within-segment margin uses a 50% estimate on the segment's n with the same design effect. That is an approximation, since Pew gives subgroup margins only on request.
- **Checks built into the script:** the assignments line up with the 5,123 rows, both weights sum to 5,123, both of Pew's margins are reproduced, segment shares add to 100%, and every segment is above the 150-respondent minimum.

## 1. Segment sizes

| Segment | Share of adults | 95% margin | Within-segment margin | Unweighted n | Build (`segment_sizes.csv`) | Verdict |
|---|---|---|---|---|---|---|
| Healthy home cooks | 25.6% | ±1.3 | ±2.9 | 1,401 | 25.6%, ±1.3, 1,401 | PASS |
| Squeezed home cooks | 27.8% | ±1.4 | ±3.0 | 1,370 | 27.8%, ±1.4, 1,370 | PASS |
| Easygoing diners-out | 23.7% | ±1.3 | ±3.1 | 1,288 | 23.7%, ±1.3, 1,288 | PASS |
| Takeout regulars | 13.0% | ±1.0 | ±4.6 | 575 | 13.0%, ±1.0, 575 | PASS |
| Everything-matters enthusiasts | 9.9% | ±0.9 | ±5.0 | 489 | 9.9%, ±0.9, 489 | PASS |

Shares, margins and n match the build to two decimals. The personas' "about ±3 points" (large segments) and "about ±5 points" (Takeout regulars, Everything-matters enthusiasts) also hold.

## 2. Food items: weighted % by segment

| Measure | All adults | Healthy home cooks | Squeezed home cooks | Easygoing diners-out | Takeout regulars | Everything-matters |
|---|---|---|---|---|---|---|
| Diet extremely/very healthy | 20.8 | 64.0 | 1.6 | 2.5 | 4.6 | 27.3 |
| Diet not too/not at all healthy | 19.9 | 0.0 | 21.6 | 8.5 | 78.4 | 16.8 |
| Cost extremely/very important | 61.8 | 48.1 | 93.0 | 28.2 | 55.0 | 98.6 |
| Convenience extremely/very important | 46.6 | 32.7 | 56.2 | 29.0 | 59.7 | 80.8 |
| Taste extremely/very important | 82.7 | 83.8 | 89.6 | 77.3 | 65.7 | 95.3 |
| Taste extremely important | 32.9 | 25.1 | 26.2 | 19.1 | 43.6 | 90.9 |
| Health extremely/very important | 52.5 | 91.4 | 46.5 | 24.6 | 16.6 | 82.4 |
| Home-cooked meal every day | 51.6 | 81.9 | 52.7 | 35.1 | 9.3 | 64.6 |
| Restaurant weekly or more | 31.4 | 24.9 | 20.3 | 47.9 | 44.5 | 23.3 |
| Restaurant a few times a year or never | 34.9 | 38.6 | 44.3 | 17.1 | 29.6 | 48.8 |
| Delivery/takeout weekly or more | 37.0 | 20.3 | 31.3 | 50.5 | 62.3 | 31.2 |
| Delivery/takeout a few times a year or never | 33.2 | 51.8 | 30.7 | 18.9 | 20.5 | 42.3 |
| Extremely/very confident knowing what's healthy | 48.8 | 83.2 | 30.3 | 41.2 | 22.4 | 64.5 |
| Healthy food very/somewhat easy to find nearby | 65.3 | 88.4 | 49.6 | 74.2 | 39.3 | 62.3 |
| Healthy food somewhat/very difficult to find nearby | 13.4 | 5.9 | 19.6 | 2.2 | 27.0 | 23.8 |
| Food prices make eating healthy a lot harder | 31.8 | 11.3 | 62.8 | 5.1 | 35.8 | 56.1 |
| Food prices make eating healthy harder (a lot or a little) | 70.1 | 56.0 | 96.4 | 52.7 | 62.8 | 83.4 |

### Top distinguishing traits (points vs. all adults, largest first)
- **Healthy home cooks:** diet very/extremely healthy +43; health very/extremely important +39; confident knowing what's healthy +34; home-cooked every day +30; healthy food easy to find +23; prices make eating healthy a lot harder −21.
- **Squeezed home cooks:** cost very/extremely important +31; prices make eating healthy a lot harder +31; prices make it harder at all +26; diet very/extremely healthy −19; confident knowing what's healthy −19; healthy food easy to find −16.
- **Easygoing diners-out:** cost important −34; health important −28; prices a lot harder −27; diet very/extremely healthy −18; eats at a restaurant only a few times a year or never −18; convenience important −18.
- **Takeout regulars:** diet not too/not at all healthy +59; home-cooked every day −42; health important −36; confident knowing what's healthy −26; healthy food easy to find −26; delivery/takeout weekly +25.
- **Everything-matters enthusiasts:** taste extremely important +58; cost important +37; convenience important +34; health important +30; prices a lot harder +24; confident knowing what's healthy +16.

## 3. Platform use (social media weight)

| Uses… | All adults | Healthy home cooks | Squeezed home cooks | Easygoing diners-out | Takeout regulars | Everything-matters |
|---|---|---|---|---|---|---|
| Facebook | 71.0 | 63.3 | 74.6 | 70.4 | 73.7 | 78.0 |
| YouTube | 84.3 | 80.6 | 88.0 | 82.8 | 86.2 | 84.8 |
| TikTok | 36.6 | 21.7 | 46.1 | 29.9 | 49.7 | 47.2 |
| X | 21.1 | 16.6 | 21.2 | 21.1 | 27.9 | 23.6 |

## 4. Comparison with the build

- **`outputs/segment_sizes.csv`:** identical (largest difference under 0.01 points).
- **`outputs/segment_profiles.csv`:** 90 cells compared (11 food rows and 4 platform rows × total and 5 segments). The largest difference is **0.40 points** (YouTube, Takeout regulars). All food rows match to within 0.01 points. The platform rows differ by 0.1–0.4 points because the build keeps code 99 in the base (counted as "doesn't use") and I drop it. I confirmed this by recomputing the build's way, which reproduces its figures exactly. Both conventions are defensible. The build's convention matches how Pew's toplines usually keep "no answer" in the base.
- **Persona figures (`docs/personas/*.md`):** 64 food and platform figures checked (63 originally, plus the taste figure added in the fix), each with its "all adults" comparison. All are within 0.6 points of my numbers, and every one rounds to the same whole number except one: Healthy home cooks' YouTube use is stated as 80% and I get 80.6%. All-adult TikTok is stated as 36% and I get 36.6%. Both gaps come from the base convention above and are under 1 point.
- **Differences over 1 point: none.**

## 5. Persona traits: flags (both fixed)

Each persona's "clear" (10+ points) and "leaning" (5–9 points) labels were rechecked against my unrounded gaps. The first run found two issues:

1. **Squeezed home cooks: TikTok is labeled clear but is a leaning.** The persona leads "Where to reach them" with "TikTok: 46% use it (all adults: 36%)," which reads as a 10-point gap. The unrounded gap is **+9.5 points** in my numbers (46.1 vs. 36.6) and +9.4 in the build's own figures (45.8 vs. 36.5). By the personas' own rule, that makes it a leaning. TikTok use is still higher than average, so the direction holds. **Fixed:** TikTok moved to "Leanings," noted as just under the 10-point bar.
2. **Takeout regulars: "taste counts more" depends on the cut.** The persona says 44% call taste *extremely* important (all adults: 33%). That is correct (+10.7). On "extremely or very important," though, this segment is **17 points below** average (65.7% vs. 82.7%). It is the only segment below average on that measure. They are more polarized on taste, not simply more taste-driven. The "Say: taste and ease first" advice rests on the narrower cut. **Fixed:** the persona now reports both cuts and calls taste "split, not simply stronger." The "Say" advice now leads with ease. To support the new figure, `scripts/profiles.py` gained a "Taste very/extremely important" row in its own section, so the trait heatmap is unchanged. The regenerated value (65.7% vs. 82.7%) matches this check. No other profile row changed.

**Clear traits the personas leave out** (not errors, but worth considering):
- **Takeout regulars: 78% call their own diet not too or not at all healthy** (all adults: 20%), **+59 points.** This is the largest gap of any segment on any item. The persona cites only the 5% who say "very/extremely healthy."
- Everything-matters enthusiasts: 49% eat at a restaurant only a few times a year or never (all adults: 35%).
- Healthy home cooks: 52% get delivery or takeout only a few times a year or never (all adults: 33%).
- Squeezed home cooks: 96% say prices make eating healthy at least a little harder (all adults: 70%).

All other traits presented as distinguishing are supported in direction and size.

## Verdict per segment

| Segment | Size | Food traits | Platforms | Persona claims | Overall |
|---|---|---|---|---|---|
| Healthy home cooks | PASS | PASS | PASS | PASS | **PASS** |
| Squeezed home cooks | PASS | PASS | PASS | PASS (TikTok flag fixed) | **PASS** |
| Easygoing diners-out | PASS | PASS | PASS | PASS | **PASS** |
| Takeout regulars | PASS | PASS | PASS | PASS (taste flag fixed) | **PASS** |
| Everything-matters enthusiasts | PASS | PASS | PASS | PASS | **PASS** |

## Not checked here
Demographics, platform frequency ("several times a day"), "online almost constantly," device type, ChatGPT, Threads and Bluesky use, the lifestyle rows, the answer-style statistic, and stability (Jaccard) figures. These were outside this check's scope. Persona figures were transcribed into the script by hand. A future wording change in a persona will not be caught unless that list is updated.

---
Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025). Analysis by John March; Pew Research Center is the source of the data only. Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here.
