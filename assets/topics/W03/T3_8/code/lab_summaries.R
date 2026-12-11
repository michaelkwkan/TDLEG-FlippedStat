# AI-generated code, checked by running. Topic 3.8 Copilot lab.
# Reveal/debrief reference: compare only after your own outputs are saved.
# Run from this topic folder: Rscript code/lab_summaries.R
cat(R.version.string, "\n")
d <- read.csv("data/w02_survey_synthetic.csv", stringsAsFactors = FALSE)
cat("rows read:", nrow(d), "\n")
# sleep_hours is text because of the "unknown" code; blanks read as ""
cat("sleep missing: blank", sum(d$sleep_hours == ""),
    " unknown", sum(d$sleep_hours == "unknown"), "\n")
sleep <- suppressWarnings(as.numeric(d$sleep_hours))  # ""/"unknown" -> NA
sleep <- sleep[!is.na(sleep)]
cat("commute missing: -99 code", sum(d$commute_min == -99), "\n")
commute <- d$commute_min[d$commute_min != -99]        # drop the -99 code
summ <- function(x) {
  n <- length(x); xs <- sort(x)
  q7 <- quantile(x, c(0.25, 0.75), type = 7, names = FALSE)  # inclusive; R default
  q6 <- quantile(x, c(0.25, 0.75), type = 6, names = FALSE)  # exclusive
  halves <- c(median(xs[1:(n/2)]), median(xs[(n/2 + 1):n]))   # median of halves
  cat(sprintf("n=%d mean=%.4f median=%.2f sd(n-1)=%.4f sd(n)=%.4f\n",
              n, mean(x), median(x), sd(x), sd(x) * sqrt((n - 1) / n)))
  cat(sprintf("Q1=%.3f Q3=%.3f (type 7, inclusive) | Q1=%.3f Q3=%.3f (type 6, exclusive)\n",
              q7[1], q7[2], q6[1], q6[2]))
  cat(sprintf("Q1=%.3f Q3=%.3f (median of halves) | min=%.1f max=%.1f range=%.1f\n",
              halves[1], halves[2], min(x), max(x), max(x) - min(x)))
}
cat("sleep_hours (hours):\n");   summ(sleep)
cat("commute_min (minutes):\n"); summ(commute)
# right = FALSE gives bins [a, b); a value on the last edge falls outside
cat("sleep hist counts [5,6) [6,7) [7,8) [8,9) [9,10):",
    hist(sleep, breaks = 5:10, right = FALSE, plot = FALSE)$counts, "\n")
cat("commute hist counts [0,20) [20,40) [40,60) [60,80) [80,100):",
    hist(commute, breaks = seq(0, 100, 20), right = FALSE, plot = FALSE)$counts, "\n")
