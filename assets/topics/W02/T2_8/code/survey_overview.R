# AI-generated code, checked by running. Topic 2.8 survey overview and bias check.
# Run from this topic folder: Rscript code/survey_overview.R
cat(R.version.string, "\n")
d <- read.csv("data/w02_survey_synthetic.csv", colClasses = "character")
# raw text first: audit blank/unknown/-99 before any type guessing
cat("rows x cols:", nrow(d), "x", ncol(d), "\n")
cat("sleep missing: blank", sum(d$sleep_hours == ""),
    " unknown", sum(d$sleep_hours == "unknown"), "\n")
cat("commute missing: -99 count", sum(d$commute_min == "-99"), "\n")
sleep <- suppressWarnings(as.numeric(d$sleep_hours))  # blank/unknown -> NA
commute <- as.numeric(d$commute_min)
commute[commute == -99] <- NA                          # -99 is a code, not minutes
cat("valid n: sleep", sum(!is.na(sleep)), " commute", sum(!is.na(commute)),
    " both", sum(!is.na(sleep) & !is.na(commute)), "\n")
cat(sprintf("sleep h: mean %.2f median %.1f sd %.2f min %.1f max %.1f\n",
            mean(sleep, na.rm = TRUE), median(sleep, na.rm = TRUE),
            sd(sleep, na.rm = TRUE), min(sleep, na.rm = TRUE),
            max(sleep, na.rm = TRUE)))                 # sd(): sample SD, n - 1
cat(sprintf("commute min: mean %.2f median %.1f sd %.2f min %.0f max %.0f\n",
            mean(commute, na.rm = TRUE), median(commute, na.rm = TRUE),
            sd(commute, na.rm = TRUE), min(commute, na.rm = TRUE),
            max(commute, na.rm = TRUE)))
cat("sleep quartiles (type 7):",
    quantile(sleep, c(.25, .75), na.rm = TRUE), "\n")  # R default type = 7
print(table(d$faculty)); print(table(d$year)); print(table(d$satisfaction_1to5))
cat(sprintf("check, wrong mean if -99 kept: %.2f (n=60)\n",
            mean(as.numeric(d$commute_min))))
