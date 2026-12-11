# Topic 14.4 figure manifest (v1.4.2)

| Figure | Slide | Source script | Data | Check |
|---|---|---|---|---|
| Rubric profile bars (3 series, bar shift=0pt) | The Profile, Not Just the Total | data/verify_T14_4_v14.py | data/fig_profile_other.csv, fig_profile_verify.csv, fig_profile_comms.csv | 7 bars, one per criterion, heights = % of max [70.0, 53.3, 60.0, 44.0, 45.0, 60.0, 80.0] PASS |
| Comment triage bars | Comment Triage, Counted | data/verify_T14_4_v14.py | data/fig_triage.csv | counts 3+5+4 sum to 12 PASS |
| Kappa decomposition bars | Agreement Beyond Chance, Plotted | data/verify_T14_4_v14.py | data/fig_kappa.csv | po=0.80, pe=0.52, kappa=0.5833 PASS |
| Review protocol flow | Review Protocol: Score Last | TikZ schematic in content.tex | none | no statistical quantities PASS |

All statistical figures are plotted with \addplot table from CSVs written
by data/verify_T14_4_v14.py; no hand-typed coordinates. Checks are logged
in outputs/figure_checks.txt and data/T14_4_v14_expected_values.txt.
