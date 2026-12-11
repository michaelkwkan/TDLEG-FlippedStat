# AI-generated code, checked by running. Run from the E2_4 folder.
pt <- read.csv("data/person_time_synthetic.csv")
sv <- read.csv("data/prevalence_survey_synthetic.csv")
sc <- read.csv("data/prevalence_scenarios_synthetic.csv")
cat("person-time rows:", nrow(pt), "missing:", sum(is.na(pt)), "\n")
cat("survey rows:", nrow(sv), "scenario rows:", nrow(sc), "\n")
rate <- pt$new_cases / pt$person_years * 1000
cat(sprintf("rates per 1000 person-years: %.1f and %.1f\n",
            rate[1], rate[2]))
ratio <- rate[1] / rate[2]
se <- sqrt(1 / pt$new_cases[1] + 1 / pt$new_cases[2])
cat(sprintf("rate ratio %.3f, log-scale Wald CI %.3f to %.3f\n",
            ratio, exp(log(ratio) - 1.96 * se),
            exp(log(ratio) + 1.96 * se)))
p <- sv$existing_cases / sv$population
z <- 1.96; n <- sv$population
den <- 1 + z^2 / n
ctr <- (p + z^2 / (2 * n)) / den
half <- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / den
cat(sprintf("prevalence %.3f, Wilson score CI %.3f to %.3f\n",
            p, ctr - half, ctr + half))
odds <- sc$incidence_per_1000_year / 1000 *
  sc$mean_duration_years
prev <- odds / (1 + odds)
for (i in seq_len(nrow(sc)))
  cat(sprintf("%s: prevalence %.2f%% (approx ID %.2f%%)\n",
              sc$scenario[i], 100 * prev[i], 100 * odds[i]))
cat(R.version.string, "\n")
