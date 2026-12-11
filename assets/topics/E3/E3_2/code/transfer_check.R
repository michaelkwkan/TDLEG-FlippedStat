# AI-generated code, checked by running (R 4.3.3, base R only).
raw <- read.csv("data/canteen_queue_synthetic.csv",
                stringsAsFactors = FALSE)
cat("rows read:", nrow(raw), "\n")
dedup <- raw[!duplicated(raw), ]
cat("after exact-duplicate removal:", nrow(dedup), "\n")
dedup$outlet <- tolower(dedup$outlet)
clean <- dedup[!is.na(dedup$wait_min) & dedup$wait_min > 0, ]
cat("analysed rows:", nrow(clean), "\n")
print(aggregate(wait_min ~ outlet, data = clean,
                FUN = function(z) c(n = length(z),
                                    mean = mean(z),
                                    sd = sd(z))))
cat("overall mean:", mean(clean$wait_min), "\n")
