# GAP ENUMERATION — FlippedStat full-scope build (Worker A)

**Date:** 2026-12-17 HKT. **Job:** enumerate, from the frozen file itself, every topic the current v12.x standalone (171 topics) does not contain, so the full-scope build can include ALL assets. Muse-only; no Copilot, no deploys, no GitHub Pages.

**Sources (all read directly in this job):**
- Frozen standalone: `website_rebuild/build/FlippedStat_v11.33_standalone.html` — 23,883,588 bytes, SHA-256 `cc9072a1ffba27abf07d6f320cda6e47e8d4ccc638337dc61f6bf5540a6c0e18`, 14,499 lines, 73 `<script>` blocks.
- Current v12.x standalone: `rewrite/consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html` — 10,497,678 bytes, SHA-256 `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657`.
- Cross-checks (not authoritative for the count): `rewrite/e5-browser/E5_FROZEN_SOURCE_EXTRACT.txt`, `rewrite/c2-browser/C2_FROZEN_SOURCE_EXTRACT.txt`, `rewrite/c3-browser/C3_FROZEN_SOURCE_EXTRACT.txt`, `rewrite/consistency-2026-12-17/VIDEO_SLIDE_MAPPING.md`, `fs_slides/SLIDES_INDEX.md` (2026-12-14), `videos/VIDEO_REGISTER.csv`.

## 1. Headline counts (all verified by direct extraction)

| Count | Value | How verified |
|---|---|---|
| Frozen authored topics | **213** | `window.FS` (script 4): `FS.units` topics = 213 AND `FS.content` keys = 213, same set (see §2) |
| v12.x topics | **171** | 171 `<div class="review-topic" id="t-…">` divs in the v12.x file; set exactly equals the `UNITS` table in `build_v12x_full.py` (order differs only in W9: file order is 9.4, 9.7, 9.5, 9.6) |
| Remainder (frozen topics NOT in v12.x) | **42** | 213 − 171, listed in §4 |
| Live site topic entries (after runtime overlays) | **231** | 24 units in live `window.FS.units` (verified in Chromium): 213 authored + C4.10 + C4.11 + D1.1–D1.16; see §5 |
| Slide-deck directories on local disk | **211** | `fs_slides/topics/` recount (VIDEO_SLIDE_MAPPING.md §(b)); NOT a topic count — see §5 |

Remainder by group (42 authored topics): E5 **13** + C2 **4** + C3 **6** + C4 **9** + C1 **4** + W HOLD/unrewritten **6** (1.4, 2.7, 6.5–6.8).
Plus live-only entries needing a scope decision (§5): C4.10, C4.11 (2) and D1.1–D1.16 (16) — 18 entries that exist on the live frozen site but are NOT part of the authored 213.

## 2. The frozen 213-topic list (IN / OUT vs v12.x)

Topic order below is the `FS.units` order (W1–W14, E1–E5, C1–C4). `FS.content` key order differs only in that E5 comes after C4 there; the sets are identical. Titles are the `FS.units` titles. Subs = number of subtopics in the unit entry. Location: every topic's unit entry and `FS.content` entry live in script block 4 (`window.FS`), which is a single line — file line **4937** (5,389,435 bytes). The byte offset distinguishes each topic inside that line (offsets below).

| # | ID | Unit | Title | Subs | In v12.x | FS.content byte offset | Units-entry byte offset |
|---:|---|---|---|---:|:---:|---:|---:|
| 1 | 1.1 | W1 | Course map and placement | 4 | IN | 8,267,639 | 8,105,021 |
| 2 | 1.2 | W1 | What statistics is | 4 | IN | 8,269,416 | 8,105,760 |
| 3 | 1.3 | W1 | Variables and measurement | 4 | IN | 8,271,175 | 8,106,648 |
| 4 | 1.4 | W1 | AI tools at CUHK | 4 | **OUT** | 8,272,935 | 8,107,590 |
| 5 | 1.5 | W1 | How a language model produces a number | 4 | IN | 8,274,542 | 8,108,788 |
| 6 | 1.6 | W1 | Excel verification workbench | 4 | IN | 8,276,092 | 8,109,813 |
| 7 | 1.7 | W1 | Running code in R or Python | 5 | IN | 8,277,510 | 8,110,716 |
| 8 | 1.8 | W1 | Capability probe | 3 | IN | 8,278,905 | 8,111,782 |
| 9 | 1.9 | W1 | Prompt contract, C.R.O.S.S. and the log | 4 | IN | 8,280,184 | 8,112,483 |
| 10 | 2.1 | W2 | Data rectangles and encoding | 4 | IN | 8,281,275 | 8,114,547 |
| 11 | 2.2 | W2 | Importing and checking | 4 | IN | 8,282,366 | 8,115,456 |
| 12 | 2.3 | W2 | Types of study | 2 | IN | 8,283,545 | 8,116,306 |
| 13 | 2.4 | W2 | Populations, frames and sampling | 4 | IN | 8,285,077 | 8,116,918 |
| 14 | 2.5 | W2 | Bias | 2 | IN | 8,286,248 | 8,117,879 |
| 15 | 2.6 | W2 | Proportions and margin of error | 3 | IN | 8,287,527 | 8,118,470 |
| 16 | 2.7 | W2 | Ethics, privacy and data protection | 4 | **OUT** | 8,288,822 | 8,119,136 |
| 17 | 2.8 | W2 | Copilot lab: survey overview and bias check | 4 | IN | 8,290,511 | 8,120,325 |
| 18 | 3.1 | W3 | Tables, rates and percentages | 5 | IN | 8,291,517 | 8,122,151 |
| 19 | 3.2 | W3 | Distribution shapes | 4 | IN | 8,292,764 | 8,123,362 |
| 20 | 3.3 | W3 | Measures of centre | 2 | IN | 8,293,822 | 8,124,182 |
| 21 | 3.4 | W3 | Position and the boxplot | 5 | IN | 8,294,989 | 8,124,775 |
| 22 | 3.5 | W3 | Measures of spread | 1 | IN | 8,296,210 | 8,125,735 |
| 23 | 3.6 | W3 | Standardisation and shape | 3 | IN | 8,297,468 | 8,126,189 |
| 24 | 3.7 | W3 | Missing data as a decision | 3 | IN | 8,298,428 | 8,126,891 |
| 25 | 3.8 | W3 | Copilot lab: summaries from three tools | 2 | IN | 8,299,515 | 8,127,651 |
| 26 | 4.1 | W4 | Comparing groups | 3 | IN | 8,300,692 | 8,129,336 |
| 27 | 4.2 | W4 | Two numerical variables | 4 | IN | 8,301,674 | 8,130,033 |
| 28 | 4.3 | W4 | Transformations | 3 | IN | 8,302,651 | 8,130,867 |
| 29 | 4.4 | W4 | Visual encoding and chart choice | 4 | IN | 8,303,747 | 8,131,643 |
| 30 | 4.5 | W4 | Misleading and accessible charts | 6 | IN | 8,304,834 | 8,132,514 |
| 31 | 4.6 | W4 | Joining and reshaping tables | 4 | IN | 8,305,949 | 8,133,841 |
| 32 | 4.7 | W4 | Reading AI-written code | 4 | IN | 8,307,242 | 8,134,885 |
| 33 | 4.8 | W4 | Audit lab: the tail and the blanks | 3 | IN | 8,308,295 | 8,135,959 |
| 34 | 4.9 | W4 | Block A exam practice and post-check | 2 | IN | 8,309,073 | 8,136,541 |
| 35 | 5.1 | W5 | Block B pre-check | 1 | IN | 8,309,397 | 8,138,147 |
| 36 | 5.2 | W5 | Experiments, sample spaces and events | 4 | IN | 8,309,713 | 8,138,469 |
| 37 | 5.3 | W5 | Interpretations and axioms | 3 | IN | 8,310,584 | 8,139,256 |
| 38 | 5.4 | W5 | Counting | 3 | IN | 8,311,419 | 8,140,093 |
| 39 | 5.5 | W5 | Addition law | 3 | IN | 8,312,418 | 8,140,750 |
| 40 | 5.6 | W5 | Multiplication law and conditional probability | 4 | IN | 8,313,257 | 8,141,336 |
| 41 | 5.7 | W5 | Independence | 3 | IN | 8,314,297 | 8,142,090 |
| 42 | 5.8 | W5 | Total probability and Bayes' theorem | 4 | IN | 8,315,222 | 8,142,683 |
| 43 | 5.9 | W5 | Screening and base rates | 2 | IN | 8,316,313 | 8,143,549 |
| 44 | 5.10 | W5 | Audit lab: two conditionals | 2 | IN | 8,317,386 | 8,144,313 |
| 45 | 6.1 | W6 | Discrete random variables | 3 | IN | 8,318,055 | 8,145,741 |
| 46 | 6.2 | W6 | Binomial distribution | 4 | IN | 8,318,979 | 8,146,506 |
| 47 | 6.3 | W6 | Poisson distribution and rare events | 3 | IN | 8,320,062 | 8,147,314 |
| 48 | 6.4 | W6 | Continuous random variables | 3 | IN | 8,321,017 | 8,148,058 |
| 49 | 6.5 | W6 | The normal distribution | 4 | **OUT** | 8,321,954 | 8,148,899 |
| 50 | 6.6 | W6 | Simulation and the law of large numbers | 4 | **OUT** | 8,322,945 | 8,149,737 |
| 51 | 6.7 | W6 | Copilot lab: rare-event risk by simulation | 2 | **OUT** | 8,323,894 | 8,150,847 |
| 52 | 6.8 | W6 | Block B exam practice and post-check | 2 | **OUT** | 8,324,880 | 8,151,490 |
| 53 | 7.1 | W7 | Block C pre-check | 1 | IN | 8,325,143 | 8,152,818 |
| 54 | 7.2 | W7 | Sampling distributions | 3 | IN | 8,325,347 | 8,153,050 |
| 55 | 7.3 | W7 | Central limit theorem | 4 | IN | 8,326,254 | 8,153,712 |
| 56 | 7.4 | W7 | t, chi-square and F distributions | 3 | IN | 8,327,225 | 8,154,452 |
| 57 | 7.5 | W7 | Point estimation | 4 | IN | 8,328,072 | 8,155,051 |
| 58 | 7.6 | W7 | Confidence intervals and coverage | 3 | IN | 8,328,991 | 8,155,874 |
| 59 | 7.7 | W7 | Interval for a mean | 3 | IN | 8,329,898 | 8,156,601 |
| 60 | 7.8 | W7 | Interval for a proportion | 2 | IN | 8,330,660 | 8,157,135 |
| 61 | 7.9 | W7 | Intervals for differences | 3 | IN | 8,331,546 | 8,157,851 |
| 62 | 7.10 | W7 | Sample size | 2 | IN | 8,332,374 | 8,158,447 |
| 63 | 8.1 | W8 | Anatomy of a hypothesis test | 5 | IN | 8,332,957 | 8,159,866 |
| 64 | 8.2 | W8 | What p-values do not mean | 2 | IN | 8,333,810 | 8,160,828 |
| 65 | 8.3 | W8 | Errors, power and effect size | 5 | IN | 8,334,680 | 8,161,386 |
| 66 | 8.4 | W8 | t-tests | 2 | IN | 8,335,594 | 8,162,436 |
| 67 | 8.5 | W8 | Chi-square and exact tests | 4 | IN | 8,336,575 | 8,162,973 |
| 68 | 8.6 | W8 | One-way ANOVA | 4 | IN | 8,337,520 | 8,164,058 |
| 69 | 8.7 | W8 | Choosing a test | 1 | IN | 8,338,631 | 8,165,107 |
| 70 | 8.8 | W8 | Multiple comparisons | 3 | IN | 8,339,423 | 8,165,531 |
| 71 | 8.9 | W8 | Research integrity | 4 | IN | 8,340,296 | 8,166,425 |
| 72 | 9.1 | W9 | Copilot lab: a three-arm trial | 2 | IN | 8,341,235 | 8,168,590 |
| 73 | 9.2 | W9 | Audit lab: the age gap | 2 | IN | 8,342,144 | 8,169,096 |
| 74 | 9.3 | W9 | Fabricated sources | 2 | IN | 8,342,811 | 8,169,805 |
| 75 | 9.4 | W9 | Capstone: question and source scan | 2 | IN | 8,343,662 | 8,170,488 |
| 76 | 9.5 | W9 | Block C exam practice and post-check | 2 | IN | 8,344,355 | 8,170,947 |
| 77 | 9.6 | W9 | Block D pre-check | 1 | IN | 8,344,568 | 8,171,462 |
| 78 | 9.7 | W9 | Correlation and its limits | 5 | IN | 8,344,767 | 8,171,694 |
| 79 | 10.1 | W10 | The simple linear model | 1 | IN | 8,345,806 | 8,173,611 |
| 80 | 10.2 | W10 | Least squares | 4 | IN | 8,346,864 | 8,174,070 |
| 81 | 10.3 | W10 | Residuals and R-squared | 5 | IN | 8,347,861 | 8,174,829 |
| 82 | 10.4 | W10 | Inference for the slope | 5 | IN | 8,348,740 | 8,175,912 |
| 83 | 10.5 | W10 | Residual diagnostics and transformations | 4 | IN | 8,349,725 | 8,177,096 |
| 84 | 10.6 | W10 | Outliers, leverage and influence | 3 | IN | 8,350,500 | 8,177,983 |
| 85 | 10.7 | W10 | Copilot lab: fit, interpret, reproduce | 2 | IN | 8,351,309 | 8,178,843 |
| 86 | 10.8 | W10 | Audit lab: two numbers and one extreme row | 3 | IN | 8,352,013 | 8,179,376 |
| 87 | 11.1 | W11 | Multiple regression | 3 | IN | 8,352,531 | 8,181,232 |
| 88 | 11.2 | W11 | Indicator variables and interaction | 3 | IN | 8,353,356 | 8,181,946 |
| 89 | 11.3 | W11 | Confounding in regression | 3 | IN | 8,354,131 | 8,182,723 |
| 90 | 11.4 | W11 | Multicollinearity | 3 | IN | 8,355,007 | 8,183,514 |
| 91 | 11.5 | W11 | Model comparison | 4 | IN | 8,355,740 | 8,184,214 |
| 92 | 11.6 | W11 | Audit lab: the verb and the missing rows | 3 | IN | 8,356,662 | 8,185,137 |
| 93 | 11.7 | W11 | Capstone: analysis plan | 1 | IN | 8,357,286 | 8,185,784 |
| 94 | 11.8 | W11 | Block D exam practice | 1 | IN | 8,357,783 | 8,186,152 |
| 95 | 12.1 | W12 | Prediction versus explanation | 3 | IN | 8,357,982 | 8,187,583 |
| 96 | 12.2 | W12 | Validation and leakage | 4 | IN | 8,358,835 | 8,188,501 |
| 97 | 12.3 | W12 | Baselines and metrics | 4 | IN | 8,359,875 | 8,189,746 |
| 98 | 12.4 | W12 | Audit lab: 98% accurate | 3 | IN | 8,360,830 | 8,190,898 |
| 99 | 12.5 | W12 | Fairness definitions | 4 | IN | 8,361,390 | 8,191,626 |
| 100 | 12.6 | W12 | Bias in data and models | 4 | IN | 8,362,248 | 8,192,734 |
| 101 | 12.7 | W12 | Audit lab: equally accurate, therefore fair? | 2 | IN | 8,363,113 | 8,193,637 |
| 102 | 12.8 | W12 | Block D post-check | 1 | IN | 8,363,631 | 8,194,084 |
| 103 | 13.1 | W13 | How generative AI fails at statistics | 3 | IN | 8,363,850 | 8,195,593 |
| 104 | 13.2 | W13 | Copilot lab: agreement is not proof | 2 | IN | 8,364,355 | 8,196,365 |
| 105 | 13.3 | W13 | Reproducibility, provenance and disclosure | 2 | IN | 8,365,034 | 8,196,968 |
| 106 | 13.4 | W13 | Communicating uncertainty | 2 | IN | 8,365,551 | 8,197,641 |
| 107 | 13.5 | W13 | Capstone: data audit | 1 | IN | 8,366,072 | 8,198,124 |
| 108 | 13.6 | W13 | Hallucination quiz and confidence survey | 2 | IN | 8,366,377 | 8,198,460 |
| 109 | 13.7 | W13 | Capstone: exploration | 1 | IN | 8,366,619 | 8,198,902 |
| 110 | 14.1 | W14 | Capstone: main analysis | 1 | IN | 8,366,927 | 8,199,980 |
| 111 | 14.2 | W14 | Capstone: verification and sensitivity | 2 | IN | 8,367,245 | 8,200,315 |
| 112 | 14.3 | W14 | Capstone: report | 1 | IN | 8,367,580 | 8,200,974 |
| 113 | 14.4 | W14 | Peer review | 1 | IN | 8,367,898 | 8,201,334 |
| 114 | 14.5 | W14 | Oral briefing | 1 | IN | 8,368,149 | 8,201,709 |
| 115 | 14.6 | W14 | Revision, reflection and exit survey | 3 | IN | 8,368,461 | 8,202,031 |
| 116 | E1.1 | E1 | Pre-check | 1 | IN | 8,368,692 | 8,203,880 |
| 117 | E1.2 | E1 | Elements of an experiment | 6 | IN | 8,368,878 | 8,204,106 |
| 118 | E1.3 | E1 | Randomisation, replication and blocking | 3 | IN | 8,369,682 | 8,205,154 |
| 119 | E1.4 | E1 | ANOVA for designed experiments | 2 | IN | 8,370,356 | 8,206,124 |
| 120 | E1.5 | E1 | Factorial designs | 3 | IN | 8,371,052 | 8,206,633 |
| 121 | E1.6 | E1 | Repeated measures, crossover and A/B/n tests | 3 | IN | 8,371,662 | 8,207,232 |
| 122 | E1.7 | E1 | Power and sample size | 1 | IN | 8,372,253 | 8,207,929 |
| 123 | E1.8 | E1 | Questionnaire design and Likert data | 4 | IN | 8,372,729 | 8,208,229 |
| 124 | E1.9 | E1 | Reliability and validity | 3 | IN | 8,373,398 | 8,209,286 |
| 125 | E1.10 | E1 | Sampling designs | 3 | IN | 8,373,930 | 8,210,027 |
| 126 | E1.11 | E1 | Non-response and weighting | 3 | IN | 8,374,611 | 8,210,681 |
| 127 | E1.12 | E1 | Rank-based tests | 3 | IN | 8,375,261 | 8,211,414 |
| 128 | E1.13 | E1 | Protocols and pre-registration | 2 | IN | 8,375,882 | 8,212,327 |
| 129 | E1.14 | E1 | Copilot lab: design a study | 2 | IN | 8,376,265 | 8,212,927 |
| 130 | E1.15 | E1 | Audit lab: four classrooms, not forty students | 2 | IN | 8,377,045 | 8,213,466 |
| 131 | E1.16 | E1 | Post-check and memo | 2 | IN | 8,377,486 | 8,213,910 |
| 132 | E2.1 | E2 | Pre-check | 1 | IN | 8,377,689 | 8,215,827 |
| 133 | E2.2 | E2 | Categorical outcomes | 2 | IN | 8,377,870 | 8,216,053 |
| 134 | E2.3 | E2 | Risks and odds | 6 | IN | 8,378,310 | 8,216,566 |
| 135 | E2.4 | E2 | Study designs and what they estimate | 2 | IN | 8,379,170 | 8,217,809 |
| 136 | E2.5 | E2 | Tests for tables | 2 | IN | 8,379,908 | 8,218,443 |
| 137 | E2.6 | E2 | Stratified tables | 2 | IN | 8,380,354 | 8,219,010 |
| 138 | E2.7 | E2 | Logistic regression | 4 | IN | 8,380,748 | 8,219,511 |
| 139 | E2.8 | E2 | Predicted probabilities | 2 | IN | 8,381,334 | 8,220,249 |
| 140 | E2.9 | E2 | Model checking | 4 | IN | 8,381,833 | 8,220,760 |
| 141 | E2.10 | E2 | Classification | 5 | IN | 8,382,451 | 8,221,656 |
| 142 | E2.11 | E2 | Counts and rates | 3 | IN | 8,383,023 | 8,222,902 |
| 143 | E2.12 | E2 | Ordinal and multinomial outcomes | 2 | IN | 8,383,470 | 8,223,621 |
| 144 | E2.13 | E2 | Copilot lab: a completion model | 2 | IN | 8,383,806 | 8,224,112 |
| 145 | E2.14 | E2 | Audit lab: odds are not risks | 1 | IN | 8,384,470 | 8,224,595 |
| 146 | E2.15 | E2 | Post-check and memo | 2 | IN | 8,384,973 | 8,224,934 |
| 147 | E3.1 | E3 | Pre-check | 1 | IN | 8,385,176 | 8,226,904 |
| 148 | E3.2 | E3 | Data pipelines in R or Python | 3 | IN | 8,385,357 | 8,227,130 |
| 149 | E3.3 | E3 | Bias-variance and overfitting | 2 | IN | 8,385,832 | 8,227,989 |
| 150 | E3.4 | E3 | Cross-validation in practice | 3 | IN | 8,386,379 | 8,228,675 |
| 151 | E3.5 | E3 | k-nearest neighbours | 3 | IN | 8,386,831 | 8,229,658 |
| 152 | E3.6 | E3 | Regularised regression | 3 | IN | 8,387,243 | 8,230,336 |
| 153 | E3.7 | E3 | Decision trees | 4 | IN | 8,387,673 | 8,231,035 |
| 154 | E3.8 | E3 | Ensembles | 3 | IN | 8,388,157 | 8,231,936 |
| 155 | E3.9 | E3 | Support vector machines and neural networks | 2 | IN | 8,388,548 | 8,232,675 |
| 156 | E3.10 | E3 | Thresholds and costs | 2 | IN | 8,388,965 | 8,233,411 |
| 157 | E3.11 | E3 | Interpretation | 3 | IN | 8,389,423 | 8,234,040 |
| 158 | E3.12 | E3 | Multiple testing and false discovery rate | 3 | IN | 8,389,973 | 8,234,912 |
| 159 | E3.13 | E3 | Model cards and intended use | 1 | IN | 8,390,362 | 8,235,839 |
| 160 | E3.14 | E3 | Working beyond chat limits | 3 | IN | 8,390,646 | 8,236,242 |
| 161 | E3.15 | E3 | Copilot lab: a modelling pipeline | 2 | IN | 8,391,057 | 8,237,118 |
| 162 | E3.16 | E3 | Held-out comparison project | 1 | IN | 8,391,824 | 8,237,706 |
| 163 | E3.17 | E3 | Post-check | 1 | IN | 8,392,113 | 8,238,121 |
| 164 | E4.1 | E4 | Pre-check | 1 | IN | 8,392,307 | 8,239,621 |
| 165 | E4.2 | E4 | Multivariate data and distance | 3 | IN | 8,392,488 | 8,239,847 |
| 166 | E4.3 | E4 | Principal component analysis | 4 | IN | 8,392,911 | 8,240,667 |
| 167 | E4.4 | E4 | Interpreting and misusing PCA | 3 | IN | 8,393,375 | 8,241,614 |
| 168 | E4.5 | E4 | Scale reliability | 3 | IN | 8,393,815 | 8,242,455 |
| 169 | E4.6 | E4 | Exploratory factor analysis | 4 | IN | 8,394,276 | 8,243,240 |
| 170 | E4.7 | E4 | k-means clustering | 4 | IN | 8,394,679 | 8,244,097 |
| 171 | E4.8 | E4 | Hierarchical clustering | 3 | IN | 8,395,154 | 8,244,950 |
| 172 | E4.9 | E4 | Cluster validity | 3 | IN | 8,395,469 | 8,245,707 |
| 173 | E4.10 | E4 | Association rules | 2 | IN | 8,395,916 | 8,246,427 |
| 174 | E4.11 | E4 | Dimension-reduction plots | 2 | IN | 8,396,375 | 8,247,015 |
| 175 | E4.12 | E4 | Copilot lab: segmentation | 2 | IN | 8,396,812 | 8,247,526 |
| 176 | E4.13 | E4 | Audit lab: three customer types | 1 | IN | 8,397,479 | 8,247,987 |
| 177 | E4.14 | E4 | Post-check and memo | 2 | IN | 8,397,892 | 8,248,308 |
| 178 | E5.1 | E5 | Pre-check | 1 | **OUT** | 8,402,724 | 8,250,559 |
| 179 | E5.2 | E5 | What makes a time series different | 3 | **OUT** | 8,402,905 | 8,250,785 |
| 180 | E5.3 | E5 | Moving averages and smoothing | 3 | **OUT** | 8,403,603 | 8,251,509 |
| 181 | E5.4 | E5 | Seasonal decomposition | 4 | **OUT** | 8,404,270 | 8,252,180 |
| 182 | E5.5 | E5 | Multiplicative model and transformations | 3 | **OUT** | 8,404,948 | 8,253,047 |
| 183 | E5.6 | E5 | Forecasting and honest evaluation | 4 | **OUT** | 8,405,652 | 8,253,770 |
| 184 | E5.7 | E5 | Autocorrelation | 3 | **OUT** | 8,406,337 | 8,254,653 |
| 185 | E5.8 | E5 | Autoregression and differencing | 4 | **OUT** | 8,407,018 | 8,255,326 |
| 186 | E5.9 | E5 | ARIMA and SARIMA | 3 | **OUT** | 8,407,725 | 8,256,256 |
| 187 | E5.10 | E5 | Forecasts in practice | 3 | **OUT** | 8,408,420 | 8,256,962 |
| 188 | E5.11 | E5 | Copilot lab: a seasonal forecast | 2 | **OUT** | 8,409,037 | 8,257,663 |
| 189 | E5.12 | E5 | Audit lab: the forecast that peeked | 1 | **OUT** | 8,409,723 | 8,258,161 |
| 190 | E5.13 | E5 | Post-check and memo | 2 | **OUT** | 8,410,266 | 8,258,484 |
| 191 | C1.1 | C1 | Starting jamovi: workspace, spreadsheet and analyses | 0 | **OUT** | 8,398,095 | 8,259,815 |
| 192 | C1.2 | C1 | Loading, importing and preparing data in jamovi | 0 | **OUT** | 8,398,252 | 8,260,041 |
| 193 | C1.3 | C1 | Descriptive statistics and graphs in jamovi | 0 | **OUT** | 8,398,391 | 8,260,282 |
| 194 | C1.4 | C1 | Tables, logical expressions and recoding in jamovi | 0 | **OUT** | 8,398,557 | 8,260,518 |
| 195 | C2.1 | C2 | Logic, induction and why assumptions are unavoidable | 0 | **OUT** | 8,398,710 | 8,261,508 |
| 196 | C2.2 | C2 | Bayes’ rule as belief updating | 0 | **OUT** | 8,398,831 | 8,261,755 |
| 197 | C2.3 | C2 | Bayes factors and Bayesian t-tests | 0 | **OUT** | 8,398,958 | 8,261,968 |
| 198 | C2.4 | C2 | Why be a Bayesian? And the limits of the argument | 0 | **OUT** | 8,399,077 | 8,262,187 |
| 199 | C3.1 | C3 | ANOVA as a linear model, and contrasts | 0 | **OUT** | 8,399,229 | 8,263,286 |
| 200 | C3.2 | C3 | ANCOVA: comparing groups after adjusting for a covariate | 0 | **OUT** | 8,399,378 | 8,263,500 |
| 201 | C3.3 | C3 | Post hoc tests and planned comparisons | 0 | **OUT** | 8,399,543 | 8,263,696 |
| 202 | C3.4 | C3 | Unbalanced factorial designs: Type I, II and III sums of squares | 0 | **OUT** | 8,399,947 | 8,263,923 |
| 203 | C3.5 | C3 | Confirmatory factor analysis and multi-trait multi-method models | 0 | **OUT** | 8,400,251 | 8,264,165 |
| 204 | C3.6 | C3 | The undiscovered statistics: what lies beyond this course | 0 | **OUT** | 8,400,555 | 8,264,359 |
| 205 | C4.1 | C4 | Case study: do stents prevent strokes? | 0 | **OUT** | 8,400,871 | 8,265,403 |
| 206 | C4.2 | C4 | Case study: a malaria vaccine, by simulation | 0 | **OUT** | 8,401,199 | 8,265,642 |
| 207 | C4.3 | C4 | Waiting for the first success: geometric and negative binomial | 0 | **OUT** | 8,401,484 | 8,265,858 |
| 208 | C4.4 | C4 | Sampling without replacement from a small population | 0 | **OUT** | 8,401,813 | 8,266,092 |
| 209 | C4.5 | C4 | Two-proportion inference: special topics | 0 | **OUT** | 8,401,958 | 8,266,307 |
| 210 | C4.6 | C4 | Pooled standard deviation and ANOVA diagnostics | 0 | **OUT** | 8,402,099 | 8,266,551 |
| 211 | C4.7 | C4 | Regression case study: Mario Kart auctions | 0 | **OUT** | 8,402,255 | 8,266,764 |
| 212 | C4.8 | C4 | Logistic regression case study: résumé callbacks and discrimination | 0 | **OUT** | 8,402,422 | 8,266,978 |
| 213 | C4.9 | C4 | Regression case studies: possums, college aid and elections | 0 | **OUT** | 8,402,561 | 8,267,261 |

Per-unit counts (authored FS): W1 9, W2 8, W3 8, W4 9, W5 10, W6 8, W7 10, W8 9, W9 7, W10 8, W11 8, W12 8, W13 7, W14 6 (= 115); E1 16, E2 15, E3 17, E4 14, E5 13 (= 75); C1 4, C2 4, C3 6, C4 9 (= 23). Total 115 + 75 + 23 = **213**. Every one of the 213 keys matches `^(\d+\.\d+|E\d+\.\d+|C\d+\.\d+)$` — no topic exists outside W/E/C numbering in the authored data.

## 3. Extraction method

### 3.1 Counting (static, no browser)
- Parsed `window.FS=` from the frozen file by brace-matching from the opening `{` (same technique as `rewrite/tools/extract_topic.py:load_fs()`), JSON-parsed it, and compared `FS.units[*].topics` (213) with `FS.content` keys (213): identical sets. Script: `work/full_gap/enumerate_static.py`; machine-readable output: `work/full_gap/frozen_topic_list.json` (+ `.csv`).
- Verified v12.x from the file itself: counted `<div class="review-topic" id="t-…">` (171, all unique) and compared the set with the `UNITS` table in `build_v12x_full.py` (exact match).
- Located every topic in the frozen file: script block 4 is one 5,389,435-byte line (line 4937), so per-topic location is the byte offset of its `"<id>":{` content key and its `"no":"<id>"` unit entry (table in §2). Other layers cited in §6 were located the same way (script index + file lines).

### 3.2 Fragment extraction (rendered, Playwright)
Lesson text is NOT stored as plain HTML: it is assembled at runtime from layered JS data (FS structure + FSI/FSA/FSM/FST atoms + widgets). Rendering is therefore the only faithful extraction — the same route as `rewrite/tools/render_extract.py` (local `http.server` + Playwright Chromium, hash `#t/<id>`). Scripts: `work/full_gap/render_frozen_html.py` (round 1, W topics), `render_frozen_html2.py` (round 2, C/D topics), `render_frozen_html3.py` (round 3, D1.14–16 rerun).

- Page load is slow on this VM (`domcontentloaded` 61–79 s for the 23.9 MB file); each topic then renders in ~5–20 s. Round 3 recorded no page errors (`page errors: []`); rounds 1–2 were stopped/crashed before their error summaries printed, but no page-error lines appear in their logs either (6 + 34 + 3 = 43 'OK' topic lines across the three logs).
- **W topics (1.4, 2.7, 6.5–6.8)** render as `article.lesson` (e.g. `id="L-1-4-1"`, class `lesson v5`). Fragment = that article's outerHTML, verbatim.
- **Companion topics (C1, C3, C4, D1)** render with **no `article` element at all**. Their `<main>` children are: `nav.fs13-ctx` (breadcrumb/context), `div.fs15-deck` (deck bar or 'no deck yet' note), `section.tophero` (title + tier), `div.wrap.topic` (lesson body). Fragment = `div.wrap.topic` outerHTML, verbatim. The hero text and deck-bar text/links are recorded in the sidecar JSON, not in the fragment — the same rule as W topics, where the deck bar also sits outside `article.lesson` (verified: `deck_bar_in_article: false` for 1.4).
- Round 1 initially failed for C1.1 (two 90 s waits, no `article.lesson`) although the page had rendered — that failure is what exposed the companion-page structure above; it was a wrong selector, not missing content. Round 2 then captured all C/D topics with the corrected selector.
- Round 2 crashed on D1.14 with `UnicodeEncodeError: lone surrogate '\ud83d'` while writing its sidecar (a page JS string contains a half emoji surrogate pair). The fragment HTML for D1.14 was already written and is clean; round 3 re-rendered D1.14–D1.16 with a sanitiser that replaces lone surrogates with U+FFFD. No fragment HTML contains U+FFFD; only D1.14's sidecar text fields were sanitised (the affected characters are in its breadcrumb/text-head strings, not lesson wording).
- Validation after extraction: all 43 fragments are valid UTF-8, start with the `<!-- FROZEN TOPIC … -->` header comment, contain their topic ID, and have a parseable sidecar JSON. Totals: **52,207 rendered lesson-body words, 2,517,571 bytes** across 43 fragments. Fragment word counts are lesson-body only; the older `rewrite/rendered/<id>.txt` counts are larger because they include page chrome (e.g. 1.4: fragment 1,313 words vs rendered .txt 5,056 words; C3.1: 1,697 vs 1,842).
- Cross-check: every fragment's opening text matches the corresponding `rewrite/rendered/<id>.txt` (same frozen source, same render route). C4.10, C4.11 and D1.1–D1.16 have NO `rendered/*.txt` counterpart (that extract covered only the 213 authored topics) — their fragments here are the first rendered extraction.

### 3.3 What a fragment is (and is not)
- It is the lesson body **as the frozen site renders it**, after all runtime layers (overlays, deck bars, archive notes, tier selectors). No wording was edited.
- It is NOT the whole topic page: breadcrumb nav, title hero, deck bar, prev/next links, sidebar and progress chrome are excluded (hero/deck data in the sidecar). The builder must supply its own page shell, as the v12.x build does.
- It is NOT a static-site-ready file on its own: interactive elements (see §6) need their runtime (MathJax/Plotly/widget JS) or a static fallback decided by the builder.

## 4. Remainder list — best available version per topic

| Topic | Best version (source) | Video | Slide PDFs (local) | Slide PDFs (remote, GitHub Pages) | Evidence |
|---|---|---|---|---|---|
| 1.4 | Frozen source, verbatim — work/full_gap/frozen_topics/1.4.html (+ 1.4.sidecar.json) | none — HOLD (no video by design) | YES — fs_slides/topics/W01/T1_4/main.pdf + main-selfstudy.pdf (v1.4.1, 95/97 pp.) | NO — 404 by design (HOLD, deliberately never uploaded) |
| 2.7 | Frozen source, verbatim — work/full_gap/frozen_topics/2.7.html (+ 2.7.sidecar.json) | YES — KQY_Utb0n2E — https://youtu.be/KQY_Utb0n2E (verified: playlist + logs) | YES — W02/T2_7 both PDFs | YES — 200/200 (2026-12-14 HEAD sweep) |
| 6.5 | Frozen source, verbatim — work/full_gap/frozen_topics/6.5.html (+ 6.5.sidecar.json) | YES — 1Fqt35E_eC8 — https://youtu.be/1Fqt35E_eC8 (verified) | YES — W06/T6_5 both PDFs | YES — 200/200 |
| 6.6 | Frozen source, verbatim — work/full_gap/frozen_topics/6.6.html (+ 6.6.sidecar.json) | YES — o3QZyloMgh0 — https://youtu.be/o3QZyloMgh0 (verified; canonical ID, duplicate X4mPPIKzU0g deleted) | YES — W06/T6_6 both PDFs | YES — 200/200 |
| 6.7 | Frozen source, verbatim — work/full_gap/frozen_topics/6.7.html (+ 6.7.sidecar.json) | YES — SzkR5L6vR7Q — https://youtu.be/SzkR5L6vR7Q (verified) | YES — W06/T6_7 both PDFs | YES — 200/200 |
| 6.8 | Frozen source, verbatim — work/full_gap/frozen_topics/6.8.html (+ 6.8.sidecar.json) | none — EXEMPT by design (assessment/admin deck) | YES — W06/T6_8 both PDFs | YES — 200/200 |
| E5.1 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.1` topic heading present) | none — EXEMPT (assessment/admin) | YES — fs_slides/topics/E5/E5_1 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.2 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.2` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_2 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.3 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.3` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_3 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.4 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.4` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_4 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.5 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.5` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_5 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.6 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.6` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_6 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.7 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.7` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_7 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.8 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.8` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_8 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.9 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.9` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_9 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.10 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.10` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_10 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.11 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.11` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_11 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.12 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.12` topic heading present) | none — PLANNED (batch_15/16) — no YouTube ID | YES — fs_slides/topics/E5/E5_12 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| E5.13 | Rewritten finalised v2 — rewrite/e5-browser/draft/E5_FINALISED_v2.md (75,046 bytes; `## E5.13` topic heading present) | none — EXEMPT (assessment/admin) | YES — fs_slides/topics/E5/E5_13 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md 2026-12-14) |
| C1.1 | Frozen source, verbatim — work/full_gap/frozen_topics/C1.1.html (+ C1.1.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/C1 directory; frozen page says "no companion slide deck for Topic C1.1 yet" | N/A — no deck to upload |
| C1.2 | Frozen source, verbatim — work/full_gap/frozen_topics/C1.2.html (+ C1.2.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/C1 directory; frozen page says "no companion slide deck for Topic C1.2 yet" | N/A — no deck to upload |
| C1.3 | Frozen source, verbatim — work/full_gap/frozen_topics/C1.3.html (+ C1.3.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/C1 directory; frozen page says "no companion slide deck for Topic C1.3 yet" | N/A — no deck to upload |
| C1.4 | Frozen source, verbatim — work/full_gap/frozen_topics/C1.4.html (+ C1.4.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/C1 directory; frozen page says "no companion slide deck for Topic C1.4 yet" | N/A — no deck to upload |
| C2.1 | Rewritten finalised v2 — rewrite/c2-browser/draft/C2_FINALISED_v2.md (59,544 bytes; `### C2.1` topic heading present) | none — PLANNED (batch_16) — no YouTube ID | YES — fs_slides/topics/C2/C2_1 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C2.2 | Rewritten finalised v2 — rewrite/c2-browser/draft/C2_FINALISED_v2.md (59,544 bytes; `### C2.2` topic heading present) | none — PLANNED (batch_16) — no YouTube ID | YES — fs_slides/topics/C2/C2_2 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C2.3 | Rewritten finalised v2 — rewrite/c2-browser/draft/C2_FINALISED_v2.md (59,544 bytes; `### C2.3` topic heading present) | none — PLANNED (batch_16) — no YouTube ID | YES — fs_slides/topics/C2/C2_3 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C2.4 | Rewritten finalised v2 — rewrite/c2-browser/draft/C2_FINALISED_v2.md (59,544 bytes; `### C2.4` topic heading present) | none — PLANNED (batch_16) — no YouTube ID | YES — fs_slides/topics/C2/C2_4 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C3.1 | Frozen source, verbatim — work/full_gap/frozen_topics/C3.1.html (+ C3.1.sidecar.json) | none — PLANNED (batch_16/17) — no YouTube ID | YES — fs_slides/topics/C3/C3_1 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C3.2 | Frozen source, verbatim — work/full_gap/frozen_topics/C3.2.html (+ C3.2.sidecar.json) | none — PLANNED (batch_16/17) — no YouTube ID | YES — fs_slides/topics/C3/C3_2 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C3.3 | Frozen source, verbatim — work/full_gap/frozen_topics/C3.3.html (+ C3.3.sidecar.json) | none — PLANNED (batch_16/17) — no YouTube ID | YES — fs_slides/topics/C3/C3_3 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C3.4 | Frozen source, verbatim — work/full_gap/frozen_topics/C3.4.html (+ C3.4.sidecar.json) | none — PLANNED (batch_16/17) — no YouTube ID | YES — fs_slides/topics/C3/C3_4 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C3.5 | Frozen source, verbatim — work/full_gap/frozen_topics/C3.5.html (+ C3.5.sidecar.json) | none — PLANNED (batch_16/17) — no YouTube ID | YES — fs_slides/topics/C3/C3_5 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C3.6 | Frozen source, verbatim — work/full_gap/frozen_topics/C3.6.html (+ C3.6.sidecar.json) | none — PLANNED (batch_16/17) — no YouTube ID | YES — fs_slides/topics/C3/C3_6 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.1 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.1.html (+ C4.1.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_1 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.2 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.2.html (+ C4.2.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_2 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.3 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.3.html (+ C4.3.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_3 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.4 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.4.html (+ C4.4.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_4 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.5 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.5.html (+ C4.5.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_5 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.6 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.6.html (+ C4.6.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_6 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.7 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.7.html (+ C4.7.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_7 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.8 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.8.html (+ C4.8.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_8 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.9 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.9.html (+ C4.9.sidecar.json) | none — PLANNED (batch_17/18) — no YouTube ID | YES — fs_slides/topics/C4/C4_9 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |

Notes on the table:
- **E5 (13)** and **C2 (4)**: best version is the rewritten finalised v2 Markdown, NOT the frozen text. E5 v2 verified this job: 75,046 bytes, `## E5.1`–`## E5.13` headings all present. C2 v2 verified: 59,544 bytes, `### C2.1`–`### C2.4` headings all present.
- **C3 (6), C4.1–9 (9), 1.4, 2.7, 6.5–6.8 (6), C1.1–4 (4)**: best version is the frozen source, verbatim fragments in `work/full_gap/frozen_topics/` (see §6 for per-topic words/bytes).
- **C1**: the frozen pages carry the fs123 archive note — 'Archived legacy topic. This page belongs to a retired code-based toolkit unit that is no longer part of the FlippedStat course route and is kept only for reference (see the unit page, #u/C1). For the current route, do this work in Excel, R or Python from the matching core topic…' — and the rendered hero retitles the topics from jamovi to R/Python (e.g. C1.1 FS title 'Starting jamovi: workspace, spreadsheet and analyses' renders as 'Starting R and Python: workspace, spreadsheet and analyses'). Whether C1 belongs in the full-scope build at all (archive vs include) is a scope decision for Kan/the coordinator; the fragments preserve the frozen pages exactly, archive note included. C1 has no slide decks and no videos.
- **1.4 (HOLD)** and **2.7**: frozen text is the only version (1.4 is on HOLD pending official CUHK/PCPD wording; its deck PDFs exist locally but are deliberately NOT on the live site — remote 404 by design). 2.7 already has a verified YouTube video and live PDFs.
- **6.5–6.7** already have verified YouTube videos and live PDFs; **6.8** has live PDFs and no video by design (EXEMPT).
- Remote PDF status rests on the SLIDES_INDEX.md HEAD sweep of 2026-12-14 (420/422 URLs HTTP 200; only the two T1_4 files 404); it was NOT re-verified live in this job.

## 5. Reconciliation — 213 vs 211, exactly

The task's expected remainder was 40 (E5 13 + C2 4 + C3 6 + C4 11 + 6 HOLD/unrewritten), giving 171 + 40 = 211, not 213. That 40-figure is wrong in **two** places, and the errors net to exactly +2:

1. **C4 is 9 topics, not 11, in the authored frozen data.** `FS.units` C4 has 9 topics (C4.1–C4.9) and `FS.content` has 9 C4 keys. The '11' came from the **slide-deck count**: `fs_slides/topics/C4/` has 11 directories (C4_1–C4_11) and VIDEO_SLIDE_MAPPING.md §(b) / SLIDES_INDEX.md report 'C4: 11' decks. Decks ≠ topics. Correction: **−2**.
2. **C1 was omitted entirely.** C1 has 4 authored topics (C1.1–C1.4) in `FS.units` and `FS.content`, with 0 subtopics each (companion topics). The 40-figure counts no C1 topics at all. Correction: **+4**.

−2 + 4 = **+2** → remainder is **42**, and 171 + 42 = **213**. ✓ No forcing, no missing topics.

### 5.1 Where the 'C4 = 11' deck count comes from (the two extra C4 topics are real — at runtime)

The frozen file DOES contain C4.10 and C4.11 — not in the authored `window.FS` data (script 4), but as **runtime additions by the v6.1 overlay Phase C layer (script 6, lines 5033–5043)**:
- `c4.topics.push(...)` adds `{"no":"C4.10","title":"Case: Simpson's paradox and confounding","subs_text":"The cautionary tale of Simpson's paradox",…}` and `{"no":"C4.11","title":"Disciplinary cases: statistics in psychology","subs_text":"On the psychology of statistics; Statistics in psychology",…}` (both `companion: true`, `subs: []`), and rewrites the C4 intro from 'These nine topics' to 'These eleven topics' plus a note that C4.10/C4.11 are supplementary disciplinary cases from other topics' reading lists.
- `Object.assign(FS.content, {…})` in the same layer adds exactly 18 content entries: C4.10, C4.11 and D1.1–D1.16 — so live `FS.content` has 213 + 18 = 231 keys (verified in Chromium: `'C4.10' in window.FS.content` etc. all true).
- Their lesson content is reading-led: FSI reading atoms in the same Phase C layer (`"C4.10":{"atoms":[{"s":"L","k":"1/the-cautionary-tale-of-simpsons-paradox",…"w":1182,…}]}`), plus a written lesson HTML for C4.10 in the fs124 layer (`var LESSONS={"C3.3", "C4.10", "C4.4", "C4.6", "C4.8", "C4.9"}`, script 64, lines 12474–12501). Both render as full topic pages at `#t/C4.10` / `#t/C4.11` (verified in Chromium; fragments extracted, §6).
- Both have slide decks on disk (C4_10, C4_11, both PDFs, remote 200/200) and PLANNED videos in VIDEO_REGISTER.csv (batch_18, no YouTube ID). That is why the deck count says 11 while the authored topic count says 9.

### 5.2 The D1 depth shelf (16 topics, also runtime-only)

The same Phase C layer pushes a 24th unit, `{"id":"D1","title":"Depth shelf: further reading and extensions",…,"shelf":true}`, with 16 topics D1.1–D1.16 ('Depth: Variables and measurement', 'Depth: Types of study', 'Depth: Populations, frames and sampling', 'Depth: Measures of centre', 'Depth: Interpretations and axioms', 'Depth: Anatomy of a hypothesis test', 'Depth: Errors, power and effect size', 'Depth: t-tests', 'Depth: Chi-square and exact tests', 'Depth: One-way ANOVA', 'Depth: Multiple comparisons', 'Depth: Model comparison', 'Prediction extension: diagnostics for the callback-rate model', 'Fairness extension: comparing groups of different sizes', 'Depth: Randomisation, replication and blocking', 'Depth: Factorial designs'). Each has 0 subs, activity 'Depth shelf', a `FS.content` entry (question + `after` + `entry` rule + minute `budget`), and FSI reading atoms. They render as full pages at `#t/D1.x` (verified; fragments extracted). They have **no** slide decks, **no** videos, **no** `FS.lessons` entries. They are reading shelves ('Every passage here was once on a topic page that carried more reading than its time allows; none was deleted'), not lesson topics — whether the full-scope build includes them is a scope decision.

### 5.3 Hypotheses checked and closed
- **'A Module 9 post-check topic'**: does not exist. The 'Topic N of 56' breadcrumb on C2/C3 pages counts a navigation grouping — E2 (15) + E3 (17) + E4 (14) + C2 (4) + C3 (6) = 56 — verified from `rewrite/rendered/*.txt` (E2.1 = Topic 1 of 56 … C3.6 = Topic 56 of 56). There is no 57th entry and no post-check topic in `FS.content`.
- **'Topics outside W/E/C numbering'**: none in the authored data (all 213 keys match the W/E/C pattern). The only non-W/E/C topics are the runtime-only D1.1–D1.16 above.
- **'The 211 figure'**: VIDEO_SLIDE_MAPPING.md §(b) counts **211 deck directories** (W 115 + E1–E5 75 + C2 4 + C3 6 + C4 11), i.e. it includes the 2 runtime-only C4 decks and excludes C1 (no decks). 211 decks vs 213 authored topics differ by exactly +2 −4 = −2. The remote 210/420 figure is the same 211 decks minus Topic 1.4 (HOLD, not uploaded). Neither figure is a topic count, and neither contradicts 213.

### 5.4 Live-only entries and their media (scope decision needed)

| Topic | Best version | Video | Slide PDFs (local) | Slide PDFs (remote) |
|---|---|---|---|---|
| C4.10 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.10.html (+ C4.10.sidecar.json) | none — PLANNED (batch_18) — no YouTube ID | YES — fs_slides/topics/C4/C4_10 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| C4.11 | Frozen source, verbatim — work/full_gap/frozen_topics/C4.11.html (+ C4.11.sidecar.json) | none — PLANNED (batch_18) — no YouTube ID | YES — fs_slides/topics/C4/C4_11 both PDFs (local disk, verified this job) | YES — 200/200 (SLIDES_INDEX.md) |
| D1.1 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.1.html (+ D1.1.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.1 yet" | N/A — no deck to upload |
| D1.2 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.2.html (+ D1.2.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.2 yet" | N/A — no deck to upload |
| D1.3 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.3.html (+ D1.3.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.3 yet" | N/A — no deck to upload |
| D1.4 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.4.html (+ D1.4.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.4 yet" | N/A — no deck to upload |
| D1.5 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.5.html (+ D1.5.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.5 yet" | N/A — no deck to upload |
| D1.6 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.6.html (+ D1.6.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.6 yet" | N/A — no deck to upload |
| D1.7 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.7.html (+ D1.7.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.7 yet" | N/A — no deck to upload |
| D1.8 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.8.html (+ D1.8.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.8 yet" | N/A — no deck to upload |
| D1.9 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.9.html (+ D1.9.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.9 yet" | N/A — no deck to upload |
| D1.10 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.10.html (+ D1.10.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.10 yet" | N/A — no deck to upload |
| D1.11 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.11.html (+ D1.11.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.11 yet" | N/A — no deck to upload |
| D1.12 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.12.html (+ D1.12.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.12 yet" | N/A — no deck to upload |
| D1.13 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.13.html (+ D1.13.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.13 yet" | N/A — no deck to upload |
| D1.14 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.14.html (+ D1.14.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.14 yet" | N/A — no deck to upload |
| D1.15 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.15.html (+ D1.15.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.15 yet" | N/A — no deck to upload |
| D1.16 | Frozen source, verbatim — work/full_gap/frozen_topics/D1.16.html (+ D1.16.sidecar.json) | none — no register row, no YouTube ID | NO — no fs_slides/topics/D1 directory; frozen page says "no companion slide deck for Topic D1.16 yet" | N/A — no deck to upload |

## 6. Extracted frozen-source fragments

Directory: `rewrite/consistency-2026-12-17/work/full_gap/frozen_topics/` — one `.html` fragment + one `.sidecar.json` per topic (43 + 43 files). Each fragment starts with a header comment giving the source file, SHA-256, the JS layer/line range, word count, page title, and the interactive elements it contains. No frozen wording was edited.

### 6.1 Fragment inventory

| Topic | Container | Words | Bytes | Buttons | Inputs | Details | MathJax (`mjx-container`) | Eq boxes | `<pre>` | Tables | Deck links (page bar) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.4 | article.lesson | 1,313 | 35,728 | 20 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| 2.7 | article.lesson | 1,506 | 37,529 | 29 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 6.5 | article.lesson | 2,775 | 244,034 | 28 | 3 | 7 | 4 | 1 | 4 | 0 | 0 |
| 6.6 | article.lesson | 2,891 | 70,466 | 31 | 5 | 4 | 2 | 0 | 2 | 0 | 0 |
| 6.7 | article.lesson | 2,071 | 43,212 | 17 | 5 | 1 | 0 | 0 | 0 | 2 | 0 |
| 6.8 | article.lesson | 1,075 | 30,506 | 16 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| C1.1 | main div.wrap.topic | 917 | 20,251 | 12 | 2 | 1 | 1 | 0 | 1 | 1 | 0 |
| C1.2 | main div.wrap.topic | 691 | 21,600 | 8 | 2 | 3 | 1 | 0 | 4 | 1 | 0 |
| C1.3 | main div.wrap.topic | 618 | 21,779 | 17 | 2 | 1 | 0 | 0 | 1 | 0 | 0 |
| C1.4 | main div.wrap.topic | 796 | 18,038 | 11 | 2 | 1 | 0 | 0 | 1 | 0 | 0 |
| C3.1 | main div.wrap.topic | 1,697 | 34,886 | 14 | 2 | 3 | 1 | 1 | 5 | 0 | 2 |
| C3.2 | main div.wrap.topic | 1,283 | 20,353 | 13 | 2 | 3 | 0 | 0 | 5 | 0 | 2 |
| C3.3 | main div.wrap.topic | 2,109 | 208,312 | 6 | 2 | 4 | 50 | 0 | 1 | 0 | 2 |
| C3.4 | main div.wrap.topic | 2,134 | 21,787 | 8 | 2 | 1 | 0 | 0 | 0 | 0 | 2 |
| C3.5 | main div.wrap.topic | 2,396 | 30,401 | 18 | 2 | 3 | 0 | 0 | 6 | 1 | 2 |
| C3.6 | main div.wrap.topic | 829 | 16,479 | 6 | 2 | 4 | 0 | 0 | 0 | 1 | 2 |
| C4.1 | main div.wrap.topic | 1,474 | 16,096 | 5 | 2 | 2 | 0 | 0 | 0 | 0 | 2 |
| C4.2 | main div.wrap.topic | 1,207 | 49,635 | 7 | 2 | 2 | 1 | 0 | 0 | 0 | 2 |
| C4.3 | main div.wrap.topic | 1,431 | 45,604 | 16 | 2 | 1 | 3 | 1 | 0 | 0 | 2 |
| C4.4 | main div.wrap.topic | 2,031 | 247,621 | 5 | 2 | 4 | 49 | 0 | 1 | 0 | 2 |
| C4.5 | main div.wrap.topic | 970 | 41,213 | 13 | 2 | 1 | 1 | 1 | 0 | 0 | 2 |
| C4.6 | main div.wrap.topic | 1,929 | 162,142 | 6 | 2 | 4 | 34 | 0 | 1 | 1 | 2 |
| C4.7 | main div.wrap.topic | 1,503 | 27,077 | 9 | 2 | 1 | 6 | 0 | 0 | 1 | 2 |
| C4.8 | main div.wrap.topic | 1,995 | 153,305 | 8 | 2 | 4 | 23 | 0 | 1 | 0 | 2 |
| C4.9 | main div.wrap.topic | 2,105 | 129,136 | 6 | 2 | 4 | 35 | 0 | 1 | 0 | 2 |
| C4.10 | main div.wrap.topic | 1,841 | 51,595 | 2 | 2 | 4 | 4 | 0 | 1 | 1 | 2 |
| C4.11 | main div.wrap.topic | 1,039 | 15,034 | 6 | 2 | 1 | 0 | 0 | 0 | 0 | 2 |
| D1.1 | main div.wrap.topic | 770 | 327,926 | 10 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| D1.2 | main div.wrap.topic | 842 | 25,109 | 10 | 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| D1.3 | main div.wrap.topic | 295 | 8,388 | 5 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.4 | main div.wrap.topic | 295 | 7,452 | 4 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.5 | main div.wrap.topic | 672 | 27,907 | 11 | 2 | 1 | 6 | 1 | 0 | 0 | 0 |
| D1.6 | main div.wrap.topic | 563 | 17,921 | 12 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.7 | main div.wrap.topic | 296 | 11,491 | 8 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.8 | main div.wrap.topic | 1,438 | 98,305 | 28 | 2 | 1 | 4 | 4 | 0 | 0 | 0 |
| D1.9 | main div.wrap.topic | 673 | 22,065 | 17 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.10 | main div.wrap.topic | 698 | 56,813 | 14 | 2 | 1 | 10 | 0 | 0 | 1 | 0 |
| D1.11 | main div.wrap.topic | 443 | 27,766 | 5 | 2 | 1 | 3 | 0 | 0 | 1 | 0 |
| D1.12 | main div.wrap.topic | 287 | 7,254 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.13 | main div.wrap.topic | 332 | 7,763 | 4 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.14 | main div.wrap.topic | 332 | 7,566 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.15 | main div.wrap.topic | 1,134 | 14,755 | 7 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| D1.16 | main div.wrap.topic | 511 | 35,271 | 7 | 2 | 1 | 3 | 0 | 0 | 1 | 0 |

Hero titles (rendered `section.tophero`, recorded in sidecars) for the companion topics — use these, not the FS titles, if the builder prints a title: e.g. C1.1 renders 'Starting R and Python: workspace, spreadsheet and analyses' (FS title says 'Starting jamovi: …'); C4.10 renders 'Case: Simpson's paradox and confounding'; D1.1 renders 'Depth: Variables and measurement'. Full hero text is in each sidecar (`hero_text`).

### 6.2 Where each topic's content lives in the frozen file (JS layers)

| Layer | Script block | File lines | What it holds |
|---|---|---|---|
| `window.FS` core data | 4 | 4937 (single 5,389,435-byte line) | `FS.units` (23 units, 213 topics, titles/subs/hours), `FS.content` (213 topic records: question/steps/worked/check/plan), `FS.lessons` (540 sub-lessons, keys like `1.4.1`, `E1.2.1` — W/E topics only; C topics have none), `FS.track` (124 reading-track records), `FS.labs`, `FS.books`, `FS.figs` |
| v6.1 overlay Phase C | 6 | 5033–5043 | Runtime additions: C4.10/C4.11 topic pushes, D1 unit push (16 topics), `Object.assign(FS.content, …)` (+18 entries), FSI reading-atom map (`TR`) incl. C4.10/C4.11/D1 atoms, C4 intro rewrite ('nine' → 'eleven' topics) |
| FSI integration map | 28 | 9301–9303 | `window.FSI_DATA` — textbook integration map (book passages/exercises mapped to topics) |
| FSI companion layer | 29 (+48 `companionBody`) | 9304–9483 | Textbook track + `FSC.companionBody(no)` — renders companion (C/D) topic pages from `FS.content` + `TR` atoms |
| fs124 C-lesson layer | 64 (`fs124js`) | 12474–12501 | `var LESSONS={"C3.3","C4.10","C4.4","C4.6","C4.8","C4.9"}` — written lesson HTML `{title, minutes, html}` for 6 topics (incl. runtime-only C4.10); 'C lessons written (D30.9) + E5/C2-C4 decks linked (D30.10)' |
| Site engine (router/renderer) | 47 | — | `topicPage(no)`: assembles a topic page from `FS.content` + `FS.lessons` subs + `FS.track` atoms + `FSI.topicOverview` + `FSC.trackHTML` + quiz/lab hosts; companion topics go through `FSC.companionBody` |
| fs123 C1 archive note | 63 (`fs123js`) | — | 'C1 archive note (Kan D30.2)': the 'Archived legacy topic…' note on C1 pages |
| fs13 / fs15 coherence layers | 59 (`fs13js`), 60 (`fs15js`) | — | `nav.fs13-ctx` breadcrumb/context; `div.fs15-deck` deck bar ('Companion slides for Topic …' / 'no companion slide deck yet' note) |
| Tail overlays fs126–fs132 | 65–72 | — | Signposting/cleanup/Expo-trial transforms applied at render; content-affecting only in the C1 retitle (jamovi → R/Python) and the C4 intro rewrite noted above |

Per-topic layer notes:
- **1.4, 2.7, 6.5–6.8**: FS core only — unit entry + `FS.content[no]` + `FS.lessons[no.*]` (1.4: 4 sub-lessons; 2.7: 4; 6.5: 4; 6.6: 4; 6.7: 2; 6.8: 2) + `FS.track` atoms. No fs124 LESSONS entry.
- **C1.1–C1.4, C2.1–C2.4, C3.1–C3.6, C4.1–C4.9**: FS core unit entry + `FS.content[no]` (`q` + `after` only — no steps/worked text) + `FSC.companionBody` + FSI atoms; `FS.lessons` has NO entries for any C topic. fs124 LESSONS html exists only for C3.3, C4.4, C4.6, C4.8, C4.9 (and C4.10). C1 pages additionally carry the fs123 archive note.
- **C4.10**: runtime topic (script 6) + `FS.content` entry (script 6) + fs124 LESSONS html + FSI atoms. **C4.11**: runtime topic + `FS.content` entry + FSI atoms only (no fs124 LESSONS entry).
- **D1.1–D1.16**: runtime topics (script 6) + `FS.content` entries (script 6) + FSI atoms only; no `FS.lessons`, no decks, no videos.

### 6.3 Interactive / non-static elements — what could NOT be carried as static HTML

Every fragment keeps the element markup, but the behaviour needs its runtime. Nothing was silently dropped: the full inventory per fragment is in its sidecar JSON (`inventory`) and summarised in its header comment. Aggregates across the 43 fragments:

| Element | Count across 43 fragments | What it is / what the builder must do |
|---|---:|---|
| `<button>` | 483 | Tier selectors, software-track filters (R/Python/Excel), quiz/check controls, stepper and reveal controls, WebR run buttons. Static HTML keeps the buttons; their JS behaviour and answer keys are NOT in the fragment. |
| `<input>` | 90 | Quiz/check answers and tier/software-track radio controls (2 per companion topic = the track filter). Behaviour + keys are runtime. |
| `<textarea>` | 86 | Free-response / reflection inputs (checks and labs). No stored answers in the fragments. |
| `<select>` | 9 | Dropdown controls (tier/track selectors in some topics). |
| `<details>` | 96 | Native collapsible blocks — these DO carry statically (native HTML behaviour, no JS needed). Kept as-is. |
| `<svg>` | 316 | Mostly rendered Plotly figure SVG snapshots embedded in the DOM (esp. 6.5, C3.3, C4.4, C4.6, C4.8, C4.9, D1.1 — see large fragments below). The picture survives statically; interactivity (hover/zoom) and the underlying figure data do not. |
| `mjx-container` (MathJax) | 241 | Typeset maths snapshots. The fragment also keeps the source `\(…\)` TeX, so a new shell with MathJax can re-typeset; without MathJax the snapshot HTML is present but unstyled. Concentrated in C3.3 (50), C4.4 (49), C4.6 (34), C4.8 (23), C4.9 (35). |
| `div.fsaeq` equation boxes | 9 | Display-equation boxes (6.5, C3.1, C4.3, C4.5, D1.5). Structure kept; typesetting needs MathJax. |
| `<pre>` code blocks | 35 | R/Python code (esp. C3/C4 companion topics). Static text — carries fully. |
| `<table>` | 13 | Data tables. Carry fully. |
| Widget mount points (61) | 61 | `div.plotly-host js-plotly-plot` / `div.jsfig` / `div.plot` (interactive Plotly figures — 1.4, 2.7, 6.5–6.7, C4.2, C4.5, D1.1, D1.5, D1.8), `div.widget lviz` (interactive visuals — 2.7, 6.5–6.7), `div.fswebr-bar` + `button.fswebr-run/upto/restore` (in-browser R/WebR — C1.1, C1.3, C1.4, C3.1, C3.2, C3.5). The mount divs and any rendered SVG are kept; the live figure/widget/WebR behaviour needs Plotly / the widget JS / WebR and the figure data, none of which is in the fragment. |
| `<canvas>` / `<iframe>` / `<video>` / `<audio>` | 0 each | None in any fragment — nothing to carry for these. |
| External links | 11 | `a[href^="http"]` inside fragments (source/attribution links). Deck/video links live in the page deck bar (outside the fragments) and are listed in §4/§5.4 instead. |

Oversized fragments (builder should note — the size is rendered Plotly SVG/figure markup embedded in the DOM, not lesson text): 6.5 (244,034 bytes / 2,775 words), C3.3 (208,312 / 2,109), C4.4 (247,621 / 2,031), C4.6 (162,142 / 1,929), C4.8 (153,305 / 1,995), C4.9 (129,136 / 2,105), D1.1 (327,926 / 770 words — the largest file with the fewest words; almost all of it is figure SVG). If the builder strips rendered figure SVG and re-injects figures from chart data, these shrink by an order of magnitude; if it keeps them, the figures display without Plotly.

### 6.4 Topics that could not be extracted cleanly

- **None of the 43 attempted topics failed.** Every authored remainder topic with frozen content, plus C4.10/C4.11 and D1.1–D1.16, produced a fragment (43/43). Two incidents occurred and were fixed in-run (see §3.2): the round-1 wrong-selector failure for companion pages, and the D1.14 lone-surrogate crash (sidecar sanitised, fragment unaffected).
- **Not extracted (by design, not failure): E5.1–E5.13 and C2.1–C2.4** — their best version is the rewritten finalised v2 Markdown (§4), so no frozen fragment was made for them. Their frozen text still exists in the frozen file (`FS.content` + `FS.lessons` + FST layer, scripts 38–39) and in `rewrite/rendered/E5.*.txt` / `C2.*.txt` if ever needed.
- **C4.10/C4.11 and D1.1–D1.16 have no `FS.lessons` sub-lesson data** (their content is FSI reading atoms + — for C4.10 only — fs124 LESSONS html). Their fragments are complete as rendered, but a builder that works from `FS.lessons` rather than rendered HTML would find nothing for them.

## 7. Files produced (this job)

- `work/full_gap/GAP_ENUMERATION.md` — this file.
- `work/full_gap/frozen_topic_list.json` / `frozen_topic_list.csv` — the 213-topic list with unit, title, subs, activity, hours, IN/OUT, and file location (line 4937 + byte offsets).
- `work/full_gap/frozen_topics/` — 43 `.html` fragments + 43 `.sidecar.json` files (listed in §6.1).
- `work/full_gap/enumerate_static.py` — static enumeration script (re-runnable, read-only on the frozen file).
- `work/full_gap/render_frozen_html.py`, `render_frozen_html2.py`, `render_frozen_html3.py` — Playwright render scripts (rounds 1–3, read-only on the frozen file).
- `work/full_gap/render_manifest.json` — combined render manifest built from the 43 sidecars (status, container, words, bytes, hero/deck-bar text, inventory per topic). `render_manifest3.json` is the round-3 raw manifest (D1.14–16). Rounds 1–2 raw manifests were not written (round 1 was stopped early to fix the selector; round 2 crashed on D1.14 before its final write); the per-topic record for rounds 1–2 is the logs + the sidecars, and the validation in §3.2/§6.4 covers all 43 fragments.

## 8. Open decisions for the coordinator / Kan (not decided here)

1. **C1 (4 topics)**: include in the full-scope build as archived reference pages, or exclude? They have no decks/videos and carry the fs123 archive note; the no-jamovi rule also bears on them (their rendered titles already say R/Python, not jamovi).
2. **C4.10 / C4.11**: include as topics (they have decks + planned videos + rendered lesson pages) or treat as deck-only? They are runtime-only in the frozen file, not part of the authored 213.
3. **D1.1–D1.16 depth shelf**: include as reading pages, or exclude? No decks/videos; reading-atom content only.
4. **1.4 HOLD**: include the frozen text (pending official wording) or keep the HOLD (page + honest 'no deck' note, decks local-only)? Its remote PDFs are 404 by design.
5. **Interactive elements (§6.3)**: for the frozen-source topics, does the builder re-activate Plotly/lviz/WebR/quiz behaviour in the new shell, or ship the fragments as static text + rendered SVG snapshots? The large SVG-embedded fragments (6.5, C3.3, C4.4, D1.1) are the immediate consequence of that choice.
