# Audit defaults explicitly: recode missing codes first.
# Run from the topic folder: Rscript code/audit_defaults.R
cat(R.version.string, "\n")
d <- read.csv("data/w02_survey_synthetic.csv",
              na.strings = c("NA", "unknown", ""))
d$commute_min[d$commute_min == -99] <- NA
cat("rows in file:", nrow(d), "\n")
cat("missing sleep_hours:", sum(is.na(d$sleep_hours)), "\n")
cat("missing commute_min:", sum(is.na(d$commute_min)), "\n")
both <- complete.cases(d$sleep_hours, d$commute_min)
cat("valid n sleep / commute / both:",
    sum(!is.na(d$sleep_hours)), "/",
    sum(!is.na(d$commute_min)), "/", sum(both), "\n")
x <- d$commute_min
cat(sprintf("commute mean (min): %.2f\n",
            mean(x, na.rm = TRUE)))
cat(sprintf("commute sample SD, n-1 (min): %.2f\n",
            sd(x, na.rm = TRUE)))
cat(sprintf("commute Q1, type 7 (min): %.2f\n",
            quantile(x, 0.25, na.rm = TRUE, type = 7)))
cat(sprintf("sleep mean, subset deletion: %.2f\n",
            mean(d$sleep_hours, na.rm = TRUE)))
cat(sprintf("sleep mean, complete-case: %.2f\n",
            mean(d$sleep_hours[both])))
o <- order(d$commute_min, d$id, na.last = TRUE)
cat("five smallest valid commutes:",
    paste(d$commute_min[o][1:5], collapse = ", "), "\n")
