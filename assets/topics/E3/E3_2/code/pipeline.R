# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic directory: Rscript code/pipeline.R
raw <- read.csv("data/mtr_commute_synthetic.csv",
                stringsAsFactors = FALSE)
cat("rows read:", nrow(raw), " cols:", ncol(raw), "\n")
cat("missing per column:\n"); print(colSums(is.na(raw)))
cat("mode labels as read:\n"); print(table(raw$mode))
dedup <- raw[!duplicated(raw), ]
cat("after exact-duplicate removal:", nrow(dedup), "\n")
dedup$mode <- tolower(dedup$mode)
cat("mode labels after recode:\n"); print(table(dedup$mode))
keep <- !is.na(dedup$journey_min) & dedup$journey_min > 0
cat("excluded, journey blank or <= 0:", sum(!keep), "\n")
clean <- dedup[keep, ]
cat("analysed rows:", nrow(clean), "\n")
agg <- aggregate(journey_min ~ mode, data = clean,
                 FUN = function(z) c(n = length(z),
                                     sum = sum(z),
                                     mean = mean(z)))
print(agg)
cat("overall mean:", mean(clean$journey_min),
    " total:", sum(clean$journey_min), "\n")
cat("R version:", R.version.string, "\n")
