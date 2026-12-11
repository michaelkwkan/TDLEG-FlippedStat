# AI-generated code, checked by running. Run: Rscript code/import_check.R
cat(R.version.string, "\n")
raw <- read.csv("data/w02_survey_synthetic.csv")  # naive: types guessed
cat("dims rows x cols:", nrow(raw), "x", ncol(raw), "\n")
cat("types:", paste(sapply(raw, class), collapse = "; "), "\n")
cat("unique/duplicated ids:", length(unique(raw$id)),
    sum(duplicated(raw$id)), "\n")
cat("sleep blank/unknown:", sum(raw$sleep_hours == ""),
    sum(raw$sleep_hours == "unknown"), "\n")
cat("commute -99 codes:", sum(raw$commute_min == -99), "\n")
cat("BEFORE commute mean/n:", round(mean(raw$commute_min), 2),
    sum(!is.na(raw$commute_min)), "\n")
d <- read.csv("data/w02_survey_synthetic.csv",
              na.strings = c("", "NA", "unknown"))  # declare text codes
d$commute_min[d$commute_min == -99] <- NA  # recode the -99 sentinel
d$faculty <- factor(d$faculty)  # nominal: explicit factor levels
cat("AFTER types sleep/commute/faculty:", class(d$sleep_hours),
    class(d$commute_min), class(d$faculty), "\n")
cat("missing by column:", colSums(is.na(d)), "\n")
cat("usable n by column:", colSums(!is.na(d)), "\n")
cat("usable both sleep+commute:",
    sum(complete.cases(d[, c("sleep_hours", "commute_min")])), "\n")
sm <- function(x) round(c(mean(x, na.rm = TRUE), median(x, na.rm = TRUE),
                          sd(x, na.rm = TRUE), range(x, na.rm = TRUE)), 2)
cat("AFTER sleep mean/med/sd/range:", sm(d$sleep_hours), "\n")
cat("AFTER commute mean/med/sd/range:", sm(d$commute_min), "\n")
f <- table(d$faculty); y <- table(d$year)  # partitions must total 60
cat("faculty counts:", paste(names(f), f, collapse = "; "), "\n")
cat("year counts:", paste(names(y), y, collapse = "; "),
    " satisfaction range:", range(d$satisfaction_1to5), "\n")
