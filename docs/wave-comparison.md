# Phase 1: Choosing the Pew ATP wave

Decision (2026-12-07): John chose W164 (food and eating, Feb 2025) over the recommended W165.
Known limit at the time: about 11 core food items, so plan for 3 to 4 segments. (The data later supported 5; see
`docs/case-study.md`.)

Data source: Pew Research Center, American Trends Panel. This comparison uses Pew's public dataset pages,
questionnaires, toplines and methodology statements (links at the bottom). Item counts come from the published
questionnaires and toplines. The downloaded datasets may have more items ("part of a larger survey"), so treat the
counts as a minimum until the codebook is opened.

Researched 2026-12-07. Pew's public ATP index ends at Wave 169 (May 2025). The newer June 2025 AI wave
(Wave 173) is not public yet.

## Round 2: public waves from 2025 (added after John asked for something newer)

Public 2025 waves are W161 to W169 (W160 is not public). These are ruled out as segmentation bases because they cover
politics, race, foreign policy or religion (brief rule 7): W161 and W167 (politics), W162 (Catholics), W163 (race,
policing, trans policy), W166 (Global Attitudes). W169 (climate, energy, health policy) is mostly policy opinion.
That leaves three:

| | W165: Media brands & social trust (Mar 10 to 16, 2025) | W164: Omnibus, food & eating (Feb 24 to Mar 2, 2025) | W168: Online fraud (Apr 2025) |
|---|---|---|---|
| Sample / margin of error | 9,482 / ±1.4 pts | 5,123 / ±1.5 pts | 9,397 / ±1.3 pts |
| Ask-all attitude & behavior items (published) | about 31: follow news, seek out news, what counts as news (7), what makes news news (5), trust in 4 source types, news-topic frequency (5), paid for news, feelings news gives (8) | about 11 food items: diet self-rating, importance of cost/convenience/taste/health (4), home-cooked/restaurant/delivery frequency (3), know what's healthy, healthy food nearby, price change. Plus 7 "how often do you hear about" health topics (awareness) | about 20, mostly scam experiences (see round 1) |
| Media habits in the same wave | Best of any wave: heard of / use / trust for about 30 named news outlets; paywall behavior. Social media platform use not seen in topline | Social media platform use + visit frequency (Facebook, YouTube, X, TikTok), news following | Social media yes/no |
| Brand relevance | High for publishers, streaming, ad buyers, media planners ("news audience segments") | High for grocery, CPG, restaurants, delivery apps ("food shopper segments") | High for financial services |
| Risks | News trust and outlet use split sharply by party. Even with political items excluded, segments may line up with party. Fine if described neutrally, but you should choose that knowingly | Thin: 11 core items supports 3 to 4 segments, not 6. Taste is near-universal (83% extremely/very important), so it won't separate people. Alcohol items asked of drinkers only | Segments driven by scam luck |
| Items to keep out of segment definitions | Political-fact items, NPR/PBS funding, Gaza item, outlet trust (profile only) | Deportation, Trump-news and press items in the same wave | Government rating |

## Recommendation (revised): W165 (news audiences, March 2025)

- It's newer: March 2025, not August 2024.
- It's the strongest dataset: largest sample (9,482), about 31 attitude/behavior items, and "where to reach them"
  answered at the level of named outlets with no join needed.
- The marketing story is clear: how Americans want and use news is a question every publisher and media buyer
  asks.
- The main risk is politics. We'd segment on news engagement (how much, which topics, what counts as news,
  willingness to pay, how news makes people feel) and keep party and outlet trust as *profile* variables only. If a
  segment turns out to be mostly one party, we report that neutrally as a finding.

If you want to avoid politics entirely: W164 (food) is the most consumer-brand-friendly option. It's the right
choice if you'd rather have 3 to 4 clean "food shopper" segments with social media habits than 5 to 6 news segments.

Still to verify on download: whether W165 includes social-trust items and social media platform use; whether W164's
public file includes the full social media platform battery. (Later answered for W164: it asks about six platforms,
Facebook, YouTube, X, TikTok, Threads and Bluesky. Instagram was not asked.)

## Round 1 comparison

| | W152: AI (Aug 12 to 18, 2024) | W127: Americans and their data (May 15 to 21, 2023) | W168: Online fraud (Apr 14 to 20, 2025) | W150: 2024 Annual Profile (Jul 15 to Aug 4, 2024) |
|---|---|---|---|---|
| Sample / margin of error | 5,410 / ±1.6 pts | 5,101 / ±1.7 pts | 9,397 / ±1.3 pts | Not stated on dataset page |
| Ask-all attitude & behavior items (published) | about 30. Excitement vs concern, personal benefit vs harm, control (2), 20-yr impact, jobs, 7 concern items, 8 "AI vs humans" items, 4 future-likelihood items, trust AI to decide, confidence in companies, AI use frequency, chatbot awareness/use | about 45. Device confidence, 5 privacy feelings, 3 worries, 6 concern/control/understanding items, privacy-policy items (3), 3 trust-in-social-media-leaders, 4 privacy actions, 7 password items, update habits (2), kids' privacy (6), AI-and-data (3) | about 20, but mostly experiences (7 scam types, money lost) and scam-message frequency (4). Few attitudes, and they're lopsided (79% "major problem", 72% heard "a lot") | Mostly demographics. Substantive items are media: follow news, 4 news platforms, 4 digital news sources, preferred platform, 13 social apps used, news on each app, news influencers |
| Form-split items (half sample only; avoid for segmentation) | 20 (impact-by-sector, jobs-by-occupation) | 8 (law enforcement access) | 8 (platform problem, vulnerability) | n/a |
| Media/platform habits in the wave | AI/chatbot use only | Social media user (yes/no), smartphone owner | Social media user, online shopping, banking, email, text | Rich (see above) |
| Can we add media habits from W150? | Yes, best fit. Same panelists 1 to 4 weeks apart; Pew says QKEY links waves | No. Its profile wave is the 2023 one (W133), contents unverified | Partly. W150 was 8+ months earlier; panelists recruited in 2025 would be missing | n/a |
| Brand relevance | High: AI features, product messaging, trust in tech brands | High: consent, personalization, data trust, password/security products | High for financial services and retail, narrow elsewhere | Media planning only, not a segmentation base |
| Sensitive content to keep out of segment definitions | Race/gender "AI design" items, government regulation items | Government/law-enforcement items, party | Government rating, party | Party, Truth Social/Rumble use, religion |
| Age of data (as of Dec. 2026) | 2.3 years | 3.5 years | 1.7 years | 2.4 years |

Every ATP dataset also carries the `F_` profile variables (age, gender, education, race, income, region, party,
religion, internet-use frequency, etc.) per Pew's ATP codebook.

## Round 1 recommendation (superseded by round 2): W152 (AI) + W150 media

- Segmentation base: about 30 attitude and behavior items asked of everyone, spanning several distinct dimensions
  (excitement/concern, personal benefit, trust, perceived competence of AI, usage). That's enough for 4 to 6
  attitude-based segments.
- "Where to reach them": this is the only candidate where we can add a verified media battery (news platforms and
  13 social apps from W150) for nearly the same people.
- Brand relevance: "How do different Americans feel about AI?" is a question brand teams are asking now.

Weaknesses:
1. The data is from August 2024. AI attitudes move fast. Pew's June 2025 AI wave isn't public yet. The case study
   has to say "as of Aug 2024."
2. Pew doesn't join waves; we would. Pew provides weights per wave and cautions about multi-wave analysis. Plan:
   weight with W152's weight, treat W150 media answers as respondent attributes, and report the match rate. Respondents
   missing from W150 get "no media data," never imputed values.
3. To verify on download: that the public W150 file actually includes the social media and news items (the dataset
   page lists no variables), and that W152 has no further items beyond the published questionnaire.
4. Many W152 items offer "Not sure." That works for latent class analysis but needs a decision for k-means.

Runner-up: W127 (privacy). It has the richest mix of attitudes and real behaviors (password manager, cookie
blocking, encrypted messaging, reading privacy policies), and its topline makes reproducing Pew's numbers easy. But it's
the oldest dataset and has no verified media habits.

Not recommended: W168 (fraud) segments people mostly on whether they've been scammed, which describes their luck
more than their attitudes. W150 alone has almost no attitudes.

## Downloads needed for W152 (not used, since John picked W164)
Two files from pewresearch.org (free account): ATP Wave 152 and ATP Wave 150. Save them in `data/raw/`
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
- W165: https://www.pewresearch.org/dataset/american-trends-panel-wave-165/ ,
  https://www.pewresearch.org/wp-content/uploads/sites/20/2025/09/SR_25.09.28_news-topics_topline.pdf ,
  https://www.pewresearch.org/journalism/2025/06/10/news-media-sources-methodology/
- W164: https://www.pewresearch.org/dataset/american-trends-panel-wave-164/ ,
  https://www.pewresearch.org/wp-content/uploads/sites/20/2025/05/PS_25.05.07_food-and-eating_topline.pdf ,
  https://www.pewresearch.org/wp-content/uploads/sites/20/2025/11/PI_2025.11.20_Social-Media-Use_ATP_TOPLINE.pdf ,
  https://www.pewresearch.org/2025/05/07/methodology-food-and-eating/
- 2025 wave list: https://www.pewresearch.org/american-trends-panel-datasets/
