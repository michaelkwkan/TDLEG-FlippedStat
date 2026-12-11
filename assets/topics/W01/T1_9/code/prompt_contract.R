# AI-generated code, checked by running. Topic 1.9 prompt contract.
# Run from this topic folder: Rscript code/prompt_contract.R
cat(R.version.string, "\n")
d <- read.csv("data/w01_quiz_synthetic.csv")   # synthetic teaching data
cat("rows in file:", nrow(d), " columns:", ncol(d), "\n")
cat("missing quiz_score:", sum(is.na(d$quiz_score)), "\n")
cat("missing study_hours:", sum(is.na(d$study_hours)), "\n")
x <- d$quiz_score                              # blanks read as NA in R
cat("valid n:", sum(!is.na(x)), "\n")
cat("sum of recorded scores:", sum(x, na.rm = TRUE), "\n")
cat("mean (na.rm = TRUE):", mean(x, na.rm = TRUE), "\n")
cat("mean without na.rm:", mean(x), "\n")      # NA propagates by default
cat("median (na.rm = TRUE):", median(x, na.rm = TRUE), "\n")
cat("sd (denominator n - 1):", sd(x, na.rm = TRUE), "\n")
cat("below 60 (threshold supplied in prompt):",
    sum(x < 60, na.rm = TRUE), "of", sum(!is.na(x)), "\n")
cat("WRONG blanks-as-zero mean:", sum(x, na.rm = TRUE) / nrow(d), "\n")
cat("mean - median:", mean(x, na.rm = TRUE) -
    median(x, na.rm = TRUE), "\n")             # skew check
