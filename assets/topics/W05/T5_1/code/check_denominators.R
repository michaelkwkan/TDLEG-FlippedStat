# AI-generated code, checked by running. Run from topic folder.
cat(R.version.string, "\n")
d <- read.csv("data/screening_counts_synthetic.csv")
cat("rows:", nrow(d), " missing counts:",
    sum(is.na(d$count)), "\n")
cat("total people n:", sum(d$count), "\n")
get <- function(cond, res)
  d$count[d$condition == cond & d$result == res]
tp <- get("yes", "positive"); fn <- get("yes", "negative")
fp <- get("no", "positive");  tn <- get("no", "negative")
cat(sprintf("prevalence: %d/%d = %.3f\n",
            tp + fn, sum(d$count), (tp + fn) / sum(d$count)))
cat(sprintf("P(positive | condition): %d/%d = %.3f\n",
            tp, tp + fn, tp / (tp + fn)))
cat(sprintf("false-positive rate: %d/%d = %.3f\n",
            fp, fp + tn, fp / (fp + tn)))
cat(sprintf("P(condition | positive): %d/%d = %.3f\n",
            tp, tp + fp, tp / (tp + fp)))
