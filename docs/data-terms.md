# Data terms: Pew ATP Wave 164

**Status: confirmed by John on 2026-12-07.**

## Which terms apply
- To download W164, John checked: "I have read and agree to the Terms of Use and Privacy Policy governing access to
  Pew Research Center datasets and account features." That links to Pew's general Terms of Use (effective 05/25/2018):
  https://www.pewresearch.org/about/terms-and-conditions/
- **Gap:** Section 13 of those terms says American Trends Panel datasets are governed by their own terms and
  conditions. Neither the W164 download page nor the download includes any ATP-specific terms, and we couldn't find
  them published. Older ATP pages mention "ATP Legal Terms and Conditions." The download's readme contains no terms.
- Until Pew confirms otherwise (info@pewresearch.org), we follow the general Terms of Use **plus** the stricter rules
  below.

## Key limits (paraphrased from the Terms of Use; check against the source)
1. **Attribution required.** Credit Pew Research Center on every output, using Pew's citation format (Sec. 2):
   "Report Title." Pew Research Center, Washington, D.C. (publication date) URL.
2. **No implied endorsement.** Nothing may suggest Pew endorses a policy, product, organization, viewpoint or our
   conclusions (Sec. 1, Sec. 13).
3. **Analyses are ours, not Pew's.** Every output carries: "Pew Research Center bears no responsibility for the
   analyses or interpretations of the data presented here." (Sec. 13 requires this for its datasets; we apply it to
   ATP data too.)
4. **No re-identification.** Never try to identify respondents or link records to other data to identify people. If
   anything looks identifying, stop and tell Pew (Sec. 14).
5. **No republishing in full.** Content may not be republished "in its entirety or in principal part" without Pew's
   written permission (Sec. 1). Keep copyright notices intact (Sec. 4).

## Project rules (stricter than the terms, per CLAUDE.md)
- Raw data (`data/raw/`: `.sav`, `.csv`, codebook, questionnaire, methodology PDFs) **never** goes in Git or anywhere
  public.
- Publish only aggregated, weighted results. No respondent-level rows, including saved segment assignments.
- Minimum group size: **150 unweighted respondents** (set by John 2026-12-07). No result is reported for any
  group or cell with fewer than 150 respondents behind it.

## Attribution block for outputs
> Data: Pew Research Center, American Trends Panel Wave 164 (Feb. 24–Mar. 2, 2025). Analysis by John March. Pew
> Research Center bears no responsibility for the analyses or interpretations of the data presented here.

## Confirmation
- [x] John read https://www.pewresearch.org/about/terms-and-conditions/ (Sections 1, 2, 4, 13, 14) and agrees with this
      summary.
- [ ] (Optional) Pew replied about ATP-specific terms. Record the date and answer here.
