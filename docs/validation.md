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
