# Topic 5.6 figure manifest (v1.4 figure protocol)

| Figure (slide) | Source script | Plotted data | Check |
|---|---|---|---|
| Pass Rates Within Each Attendance Group (bars 0.80 / 0.45) | data/verify_T5_6_v14.py from data/tutorial_synthetic.csv | data/fig_pass_rates.csv via \addplot table | PASS: 2 bars, one per group; heights in [0,1], equal 80/100 and 45/100; group denominators sum to n=200 |
| One Numerator, Two Denominators (bars 0.80 / 0.64) | data/verify_T5_6_v14.py from data/tutorial_synthetic.csv | data/fig_two_directions.csv via \addplot table | PASS: 2 bars; heights equal 80/100 and 80/125; shared numerator 80, denominators 100 and 125 asserted |
| Conditioning Shrinks the Sample Space (die diagram) | TikZ schematic, exact outcomes {1..6} | none (not a statistical plot) | PASS: surviving outcomes {2,4,6}, favourable {4,6}, 2/3 asserted in verify script |
| Trees: Multiply Along Paths, Add Across Paths (tree diagram) | TikZ schematic, exact fractions from 5R/3B urn | none (not a statistical plot) | PASS: path probabilities 20/56, 15/56, 15/56, 6/56 sum to 1, asserted in verify script |
