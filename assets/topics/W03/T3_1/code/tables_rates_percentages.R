# AI-generated code, checked by running. Topic 3.1 tables, rates, percentages.
# Run from this topic folder: Rscript code/tables_rates_percentages.R
cat(R.version.string, "\n")
s <- read.csv("data/survey_synthetic.csv", stringsAsFactors = FALSE)
cat("survey rows:", nrow(s), " missing faculty:",
    sum(is.na(s$faculty) | s$faculty == "missing"), "\n")
fac <- table(s$faculty)                       # frequency table (counts)
print(fac)
cat("relative frequency (% of", sum(fac), "students):\n")
print(round(100 * prop.table(fac), 1))        # denominator: all 60 students
loans <- read.csv("data/loans_reconstructed_counts.csv")
tab <- xtabs(count ~ application_type + homeownership, data = loans)
cat("loans total:", sum(tab), "\n"); print(addmargins(tab))  # cells + margins
cat("row % (denominator: each row total):\n")
print(round(100 * prop.table(tab, margin = 1), 1))  # margin=1: within row
cat("column % (denominator: each column total):\n")
print(round(100 * prop.table(tab, margin = 2), 1))  # margin=2: within column
cat("P(rent | individual) =", tab["individual", "rent"], "/",
    sum(tab["individual", ]), "=", round(100 * tab["individual", "rent"] /
    sum(tab["individual", ]), 1), "% of individual applicants\n")
cat("P(individual | rent) =", tab["individual", "rent"], "/",
    sum(tab[, "rent"]), "=", round(100 * tab["individual", "rent"] /
    sum(tab[, "rent"]), 1), "% of renters\n")
cat("check row % sums:", rowSums(round(100 * prop.table(tab, 1), 1)), "\n")
cat("check column % sums:", colSums(round(100 * prop.table(tab, 2), 1)), "\n")
r <- read.csv("data/rates_synthetic.csv")
r$rate_per_1000 <- round(r$cases / r$residents * 1000, 2)  # events / at risk
print(r[1:2, ])
cat("pooled A+B per 1,000:", round(sum(r$cases[1:2]) /
    sum(r$residents[1:2]) * 1000, 2), "(weight by population)\n")
ch <- read.csv("data/changes_synthetic.csv")
ch$pp_change <- ch$after_pct - ch$before_pct              # percentage points
ch$relative_pct <- round(100 * (ch$after_pct - ch$before_pct) /
                         ch$before_pct, 1)                # % of the base
print(ch)
