# AI-generated code, checked by running. Topic 1.8 capability probe.
# Run from this topic folder: Rscript code/capability_probe.R
cat(R.version.string, "\n")
d <- read.csv("data/w01_quiz_synthetic.csv")   # synthetic teaching data
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing quiz_score:", sum(is.na(d$quiz_score)), "\n")  # blank -> NA
x <- d$quiz_score[!is.na(d$quiz_score)]        # blanks excluded, not 0
cat("scores used:", length(x), " sum:", sum(x), "\n")
cat("mean:", round(mean(x), 2), "\n")          # needs na.rm if NAs kept
cat("median:", median(x), "\n")
cat("sample SD (n-1):", round(sd(x), 2), "\n") # sd() divides by n - 1
cat("population SD (n):", round(sd(x) * sqrt((length(x)-1)/length(x)), 2), "\n")
bins <- cut(x, breaks = seq(30, 90, by = 10), right = FALSE)
cat("histogram [30,40)...[80,90):", as.integer(table(bins)), "\n")
cat("histogram total:", sum(table(bins)), "\n")  # must equal scores used
cat("mean - median:", round(mean(x) - median(x), 2), "\n")  # skew check
cat("wrong blanks-as-zero mean:", round(sum(x) / nrow(d), 2), "\n")
