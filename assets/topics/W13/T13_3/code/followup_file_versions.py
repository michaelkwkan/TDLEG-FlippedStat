# AI-generated code, checked by running (Python 3.12.3).
# Follow-up: what changes when the file version changes?
# Run from the topic folder: python3 code/followup_file_versions.py
import hashlib
import pandas as pd
from scipy import stats
for path in ("data/lab_file_v1_synthetic.csv",
             "data/lab_file_v2_synthetic.csv"):
    d = pd.read_csv(path)
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    app = d.loc[d.group == "app", "outcome_score"].dropna()
    no = d.loc[d.group == "no_app", "outcome_score"].dropna()
    w = stats.ttest_ind(app, no, equal_var=False)  # Welch
    print(path)
    print(" sha256 first 16:", digest[:16], "rows:", len(d),
          "analysed:", int(d.outcome_score.notna().sum()))
    print(" Welch diff:", round(app.mean() - no.mean(), 4),
          "p:", round(w.pvalue, 4))
print("Same procedure, new file version: hash, analysed n and p")
print("all change, so quote the version with every number.")
