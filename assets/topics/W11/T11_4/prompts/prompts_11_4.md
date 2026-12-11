# Topic 11.4 prompts (source only; students copy from the slides)

Copy-ready plain-text files shown verbatim on the slides:

- `weak_prompt.txt` — weak prompt, shown only for contrast; do not use.
- `improved_prompt.txt` — improved prompt for `housing_synthetic.csv`
  (62 rows, `-99` missing, valid n = 60), pasted after the five-clause
  contract from Topic 1.4 into Copilot (CUHK account); synthetic or
  approved open data only.
- `followup_prompts.txt` — five follow-ups (debugging, defaults,
  assumptions, remedies, cross-check).
- `transfer_prompt.txt` — method-transfer prompt for
  `transfer_marketing_synthetic.csv` (n = 48).
- `prompt_card.txt` — reusable prompt card with blanks.

Code checked by running: `code/multicollinearity_11_4.R` (R 4.3.3, base R;
`car::vif` not run because package car is not installed in this
environment — the auxiliary-regression VIFs it would report are computed
directly) and `code/multicollinearity_11_4.py` (Python 3.12.3,
statsmodels 0.15.0, pandas 2.1.4, numpy 1.26.4). Verbatim outputs in
`outputs/`. No jamovi.
