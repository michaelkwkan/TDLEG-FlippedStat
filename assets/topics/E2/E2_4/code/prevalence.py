# AI-generated code, checked by running. Run from the E2_4 folder.
import math, platform
import pandas as pd, scipy
pt = pd.read_csv("data/person_time_synthetic.csv")
sv = pd.read_csv("data/prevalence_survey_synthetic.csv")
sc = pd.read_csv("data/prevalence_scenarios_synthetic.csv")
print("person-time rows:", len(pt),
      "missing:", int(pt.isna().sum().sum()))
print("survey rows:", len(sv), "scenario rows:", len(sc))
rate = pt.new_cases / pt.person_years * 1000
print(f"rates per 1000 person-years: {rate[0]:.1f} "
      f"and {rate[1]:.1f}")
ratio = rate[0] / rate[1]
se = math.sqrt(1 / pt.new_cases[0] + 1 / pt.new_cases[1])
print(f"rate ratio {ratio:.3f}, log-scale Wald CI "
      f"{math.exp(math.log(ratio) - 1.96 * se):.3f} to "
      f"{math.exp(math.log(ratio) + 1.96 * se):.3f}")
p = sv.existing_cases[0] / sv.population[0]
z, n = 1.96, sv.population[0]
den = 1 + z**2 / n
ctr = (p + z**2 / (2 * n)) / den
half = z * math.sqrt(p * (1 - p) / n +
                     z**2 / (4 * n**2)) / den
print(f"prevalence {p:.3f}, Wilson score CI "
      f"{ctr - half:.3f} to {ctr + half:.3f}")
odds = (sc.incidence_per_1000_year / 1000 *
        sc.mean_duration_years)
prev = odds / (1 + odds)
for i in range(len(sc)):
    print(f"{sc.scenario[i]}: prevalence "
          f"{100 * prev[i]:.2f}% (approx ID "
          f"{100 * odds[i]:.2f}%)")
print("Python", platform.python_version(),
      "pandas", pd.__version__, "scipy", scipy.__version__)
