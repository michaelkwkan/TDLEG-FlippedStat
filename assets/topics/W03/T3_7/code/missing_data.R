# AI-generated code, checked by running (Topic 3.7: missing data)
# Run from the topic folder: Rscript code/missing_data.R
cat(R.version.string, "\n")
d <- read.csv("data/survey_sleep_commute_synthetic.csv",
              stringsAsFactors = FALSE)
cat("rows in file:", nrow(d), "\n")
cat("sleep missing (blank or unknown):",
    sum(d$sleep_hours == "" | d$sleep_hours == "unknown"), "\n")
cat("commute missing (code -99):", sum(d$commute_min == -99), "\n")
sleep <- suppressWarnings(as.numeric(d$sleep_hours))  # blank/unknown -> NA
commute <- d$commute_min
commute[commute == -99] <- NA                          # declare the code
cat("mean(sleep), default na.rm = FALSE:", mean(sleep), "\n")
cc <- complete.cases(sleep, commute)
cat("complete cases (both valid):", sum(cc), "\n")
summ <- function(x, label) cat(sprintf(
  "%s: n = %d, mean = %.2f, median = %.1f, sd = %.3f\n",
  label, sum(!is.na(x)), mean(x, na.rm = TRUE),
  median(x, na.rm = TRUE), sd(x, na.rm = TRUE)))  # sd divides by n - 1
summ(sleep, "available-case sleep (h)  ")
summ(commute, "available-case commute (min)")
summ(sleep[cc], "complete-case sleep (h)   ")
summ(commute[cc], "complete-case commute (min)")
tot <- sum(sleep, na.rm = TRUE)
cat(sprintf("sleep sensitivity bounds, missing in [4, 10] h: [%.2f, %.2f]\n",
            (tot + 4 * 4) / 60, (tot + 4 * 10) / 60))
filled <- sleep
filled[is.na(filled)] <- mean(sleep, na.rm = TRUE)  # audit only, not advice
cat(sprintf("mean-fill audit: sd %.3f (n=56) -> %.3f (n=60); naive SE %.3f -> %.3f\n",
            sd(sleep, na.rm = TRUE), sd(filled),
            sd(sleep, na.rm = TRUE) / sqrt(56), sd(filled) / sqrt(60)))
