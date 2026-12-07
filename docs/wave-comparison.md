# Phase 1: Choosing the Pew ATP wave

Data source: Pew Research Center, American Trends Panel. This comparison is based on Pew's public dataset pages,
questionnaires/toplines and methodology statements (links at the bottom). Item counts come from the published
questionnaires/toplines; the downloaded datasets may contain more items ("part of a larger survey"), so counts are a
floor until we open the codebook.

Researched 2026-12-07. Pew's public ATP index currently ends at Wave 169 (May 2025). The newer June 2025 AI wave
(Wave 173) is **not yet public**.

## Comparison

| | **W152: AI** (Aug 12–18, 2024) | **W127: Americans and their data** (May 15–21, 2023) | **W168: Online fraud** (Apr 14–20, 2025) | **W150: 2024 Annual Profile** (Jul 15–Aug 4, 2024) |
|---|---|---|---|---|
| Sample / margin of error | 5,410 / ±1.6 pts | 5,101 / ±1.7 pts | 9,397 / ±1.3 pts | Not stated on dataset page |
| Ask-all attitude & behavior items (published) | ~30. Excitement vs concern, personal benefit vs harm, control (2), 20-yr impact, jobs, 7 concern items, 8 "AI vs humans" items, 4 future-likelihood items, trust AI to decide, confidence in companies, AI use frequency, chatbot awareness/use | ~45. Device confidence, 5 privacy feelings, 3 worries, 6 concern/control/understanding items, privacy-policy items (3), 3 trust-in-social-media-leaders, 4 privacy actions, 7 password items, update habits (2), kids' privacy (6), AI-and-data (3) | ~20, but mostly **experiences** (7 scam types, money lost) and scam-message frequency (4). Few attitudes, and they're lopsided (79% "major problem", 72% heard "a lot") | Mostly demographics. Substantive items are media: follow news, 4 news platforms, 4 digital news sources, preferred platform, 13 social apps used, news on each app, news influencers |
| Form-split items (half sample only; avoid for segmentation) | 20 (impact-by-sector, jobs-by-occupation) | 8 (law enforcement access) | 8 (platform problem, vulnerability) | — |
| Media/platform habits in the wave | AI/chatbot use only | Social media user (yes/no), smartphone owner | Social media user, online shopping, banking, email, text | **Rich** (see above) |
| Can we add media habits from W150? | **Yes, best fit.** Same panelists 1–4 weeks apart; Pew says QKEY links waves | No. Its profile wave is the 2023 one (W133), contents unverified | Partly. W150 was 8+ months earlier; panelists recruited in 2025 would be missing | n/a |
| Brand relevance | High: AI features, product messaging, trust in tech brands | High: consent, personalization, data trust, password/security products | High for financial services and retail, narrow elsewhere | Media planning only, not a segmentation base |
| Sensitive content to keep out of segment definitions | Race/gender "AI design" items, government regulation items | Government/law-enforcement items, party | Government rating, party | Party, Truth Social/Rumble use, religion |
| Age of data today | 2.3 years | 3.5 years | 1.7 years | 2.4 years |

Every ATP dataset also carries the `F_` profile variables (age, gender, education, race, income, region, party,
religion, internet-use frequency, etc.) per Pew's ATP codebook.

## Recommendation: W152 (AI), with media habits joined from W150

- **Segmentation base:** ~30 attitude and behavior items asked of everyone, spanning several distinct dimensions
  (excitement/concern, personal benefit, trust, perceived competence of AI, usage). That's enough for 4–6
  attitude-based segments.
- **"Where to reach them":** this is the only candidate where we can add a verified media battery (news platforms and
  13 social apps from W150) for nearly the same people.
- **Brand relevance:** "How do different Americans feel about AI?" is a question brand teams are asking now.

**Weaknesses, stated plainly:**
1. **The data is from August 2024.** AI attitudes move fast. Pew's June 2025 AI wave isn't public yet. The case study
   has to say "as of Aug 2024."
2. **The media join is ours, not Pew's.** Pew provides weights per wave and cautions about multi-wave analysis. Plan:
   weight with W152's weight, treat W150 media answers as respondent attributes, and report the match rate. Respondents
   missing from W150 get "no media data," never imputed values.
3. **To verify on download:** that the public W150 file actually includes the social media and news items (the dataset
   page lists no variables), and that W152 has no further items beyond the published questionnaire.
4. Many W152 items offer "Not sure." That works for latent class analysis but needs a decision for k-means.

**Runner-up: W127 (privacy).** It has the richest mix of attitudes and real behaviors (password manager, cookie
blocking, encrypted messaging, reading privacy policies), and its topline makes reproducing Pew's numbers easy. But it's
the oldest dataset and has no verified media habits.

**Not recommended:** W168 (fraud) segments people mostly on whether they've been scammed, which describes their luck
more than their attitudes. W150 alone has almost no attitudes.

## What John downloads if he picks W152
Two files from pewresearch.org (free account): **ATP Wave 152** and **ATP Wave 150**. Save them in `data/raw/`
(Git ignores it). Read the terms in each download and we'll summarize them in `docs/data-terms.md` before any analysis.

## Sources
- ATP dataset index and profile-variable codebook: https://www.pewresearch.org/american-trends-panel-datasets/ ,
  https://www.pewresearch.org/wp-content/uploads/2018/05/Codebook-and-instructions-for-working-with-ATP-data.pdf
- W152: https://www.pewresearch.org/dataset/american-trends-panel-wave-152/ ,
  https://www.pewresearch.org/wp-content/uploads/sites/20/2025/03/pi_2025.04.03_us-public-and-ai-experts_questionnaire.pdf ,
  https://www.pewresearch.org/internet/2025/04/03/us-public-and-ai-experts-methodology/
- W127: https://www.pewresearch.org/dataset/american-trends-panel-wave-127/ ,
  https://www.pewresearch.org/internet/wp-content/uploads/sites/9/2023/10/PI_2023.10.18_Data-Privacy_TOPLINE.pdf ,
  https://www.pewresearch.org/internet/2023/10/18/data-privacy-methodology-2/
- W168: https://www.pewresearch.org/dataset/american-trends-panel-wave-168/ ,
  https://www.pewresearch.org/wp-content/uploads/sites/20/2025/07/PI_2025.07.31_Scams_TOPLINE.pdf ,
  https://www.pewresearch.org/2025/07/31/scams-online-methodology/
- W150: https://www.pewresearch.org/dataset/american-trends-panel-wave-150/ ,
  https://pewresearch.org/wp-content/uploads/sites/20/2024/11/PJ_2024.11.18_news-influencers_questionnaire.pdf
- W173 (not yet public): https://www.pewresearch.org/science/2025/09/17/ai-impact-on-people-society-methodology/
