# Audience Segmentation & Personas (Pew American Trends Panel) — project brief

## What this is
A portfolio project showing market research skill: take a nationally representative public survey, find meaningful audience segments, size them, and turn them into personas a brand or media team could actually use.

**Data:** one wave of Pew Research Center's American Trends Panel (ATP), downloaded as case-level microdata (SPSS .sav files) with a free Pew account.

**Deliverables:**
1. A segmentation of U.S. adults on attitudes and behaviors (not demographics).
2. A **sized** profile of each segment: weighted share of adults with an uncertainty range, demographics, attitudes, and media/platform habits as far as the wave measures them.
3. Persona one-pagers for each segment, written for a marketer.
4. An interactive segment explorer (stretch goal) and a case study.

## Who I'm working with
- John: brand strategist with an M.S. in Creative Brand Management and a B.A. in Mathematical Economics. He has finished several Python projects and is still a beginner programmer.
- Before each step, explain in 2–3 plain sentences what we're doing and why. Give exact terminal commands one at a time. Keep steps small and commit after each working step.
- He wants direct, honest feedback. If segments are weak or the wave can't support the goal, say so.
- Builds on his **personal computer and accounts**. No employer data.

## Coding principles
Adapted from the Karpathy guidelines (https://github.com/multica-ai/andrej-karpathy-skills; MIT license):
1. **Think before coding.** State assumptions, point out tradeoffs and ask John when something is unclear.
2. **Simplicity first.** The least code that does the job, but never remove a validation step from this brief.
3. **Surgical changes.** Change only what the task needs.
4. **Define how you'll check it, then check it.** Say how we'll know each step worked, and don't call it done until the check passes.

## Hard rules
1. **Follow Pew's terms.** John downloads the data himself after agreeing to Pew's Terms & Conditions. Before building anything, have John read the terms that come with the download and summarize the key limits in `docs/data-terms.md`. Until confirmed otherwise, assume **raw Pew data must not be posted publicly**: keep it out of the Git repo (`.gitignore`) and publish only aggregated results.
2. **Attribute properly, never imply endorsement.** Credit Pew Research Center as the data source on every output. Pew's analysis is ours, not theirs. Never suggest Pew endorses this project, a brand or a conclusion.
3. **Use the survey weights** for anything describing the population (segment sizes, percentages, profiles). Unweighted numbers describe the sample, not U.S. adults. Read Pew's methodology statement for the chosen wave and follow its guidance on weights and margins of error.
4. **Never fabricate statistics.** Every number comes from the data or a cited source.
5. **Personas are summaries, not people.** Persona names are labels. Never invent quotes and present them as real respondents' words. Any illustrative detail is clearly marked as illustrative.
6. **Small groups:** don't report results for subgroups too small to be reliable. Set a minimum respondent count with John and follow it.
7. **Neutral on sensitive topics.** If the chosen wave involves politics, religion or other sensitive topics, segments describe attitudes neutrally, and politics stays out of segment definitions unless John explicitly chooses it.

## Phase 1: Choose the wave (decide with John)
Pew datasets are organized by wave, each covering one or two topics. Shortlist 3–4 recent waves and compare them on:
- Enough **attitude and behavior questions** to segment on (ideally 10+ related items).
- **Media and platform habits** (social media, news sources, devices) for the profiles. Check whether the wave includes them or whether ATP profile variables can be joined; read Pew's ATP instructions on profile variables before assuming.
- Sample size large enough for 4–6 segments with reliable profiles.
- **Marketing relevance:** would a brand team care about these segments?

Starting candidates to evaluate (confirm topics and contents from the codebooks): the 2024 Annual Profile Survey, the April 2025 wave on online fraud (relevant to financial services), the August 2024 wave on artificial intelligence, and the May 2023 wave "Americans and their data" (privacy and trust). Present a comparison table and a recommendation; John decides.

## Method
- **Segment on attitudes and behaviors, then profile on demographics and media.** Demographic segments are easy to make and hard to use.
- **Choose the clustering method with John,** with tradeoffs. Survey answers are mostly categorical or ordinal, so consider latent class analysis alongside k-means or k-prototypes. Verify any Python package's current documentation before using it.
- **Pick the number of segments with evidence and judgment:** fit statistics, stability, minimum segment size and whether each segment is distinct and useful. Show John 2–3 candidate solutions before choosing.
- **Stability check:** re-run on random halves or bootstrap samples. Segments that fall apart don't get reported.
- **Sizing:** weighted share of adults per segment, with an uncertainty range that follows Pew's methodology for the wave.
- **What makes each segment different:** for each segment, the attitudes and behaviors that most distinguish it from everyone else, as weighted percentages compared with the total.

## Accuracy checks (required before publishing)
1. **Reproduce Pew's published numbers.** Choose 5 or more headline figures from Pew's own report on the chosen wave and recompute them from the microdata with the weights. They should match Pew's published results (allowing for rounding). This proves the data and weights are handled correctly before any segmentation.
2. **Automated checks:** weights sum to the expected total, segment shares add to 100%, no segment below the minimum size, and missing or "refused" answers coded the way the codebook says.
3. **Stability results** recorded in `docs/validation.md`.
4. **Independent numbers check:** a fresh Claude Code session that hasn't seen the build recomputes each segment's size and the top distinguishing traits from the saved segment assignments and raw data, and compares.

## Outputs
- `docs/segments.md`: segment summaries with sizes and key traits.
- Persona one-pagers: segment name, size, "what they believe," "how they behave," "where to reach them," "what to say/avoid," and a short "why this matters for brands." Every number is sourced to the data; illustrative content is marked.
- Charts: segment sizes, a trait heatmap (segments × key attitudes) and media habits by segment.
- Stretch: a simple interactive explorer showing aggregated results only.
- Case study: the problem, why this wave, the method, how the number of segments was chosen, validation, personas, limitations and attribution to Pew.

## Phases
0. **Setup:** folder, virtual environment, Git, `.gitignore` (raw data excluded).
1. **Choose the wave** (above). John downloads it and reads the terms.
2. **Understand and prepare the data:** codebook review, recoding, missing values, weights, then accuracy check 1.
3. **Segmentation:** candidate solutions, stability, John picks.
4. **Profiles and sizing,** plus automated checks.
5. **Personas and charts.**
6. **Independent numbers check** (accuracy check 4).
7. **Case study and README** (stretch: explorer).

## Current status
Phase 0 done. Phase 1 decided (2026-12-07): **ATP Wave 164** (Feb 24–Mar 2, 2025), segmenting on its food & eating items, profiling with its social media items. See `docs/wave-comparison.md`. W164 downloaded to `data/raw/W164_Mar25/` (Git-ignored). Terms read and summarized in `docs/data-terms.md` (confirmed 2026-12-07). Minimum reportable group: **150 unweighted respondents** (hard rule 6). Phase 2 done (accuracy check 1 passed, see `docs/validation.md`). Phase 3: latent class analysis (StepMix); John chose **5 segments** on 2026-12-07; all 5 passed per-segment stability. Phase 4 done: sizes, profiles and automated checks in `docs/segment-profiles.md` / `docs/validation.md`. Phase 5 done: charts in `outputs/charts/`, `docs/segments.md`, personas in `docs/personas/`, numbers checked by `scripts/check_personas.py`. Segment names approved by John (2026-12-07). Phase 6 done (2026-12-07): independent recompute passed for all 5 segments, largest difference 0.4 points; two persona wordings fixed. See `docs/independent-check.md`. Phase 7 done (2026-12-08): `docs/case-study.md` and `README.md`, both number-checked by `scripts/check_personas.py`. Stretch goal done (2026-12-08): `explorer/index.html`, built by `scripts/explorer.py` from aggregated tables only; all 235 displayed figures checked against the data in the browser. All phases complete.
