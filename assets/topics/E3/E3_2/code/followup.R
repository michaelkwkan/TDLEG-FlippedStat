# AI-generated code, checked by running (R 4.3.3, base R only).
# Follow-ups: sd denominator, recode counts, wide-to-long reshape.
# Day 2 below is illustrative (day 1 + 2); only the row count matters.
raw <- read.csv("data/mtr_commute_synthetic.csv",
                stringsAsFactors = FALSE)
dedup <- raw[!duplicated(raw), ]; dedup$mode <- tolower(dedup$mode)
clean <- dedup[!is.na(dedup$journey_min) &
               dedup$journey_min > 0, ]
cat("sd by mode, R sd() divides by n - 1:\n")
print(tapply(clean$journey_min, clean$mode, sd))
cat("direct vs interchange:\n")
print(table(ifelse(clean$transfers == 0, "direct",
                   "interchange")))
cat("journey bands <30, 30-45, >45:\n")
print(table(cut(clean$journey_min, c(-Inf, 30, 45, Inf))))
wide <- data.frame(id = clean$id, day1 = clean$journey_min,
                   day2 = clean$journey_min + 2)
long <- reshape(wide, varying = c("day1", "day2"),
                direction = "long", timevar = "day",
                v.names = "journey_min")
cat("wide rows:", nrow(wide), " long rows:", nrow(long), "\n")
cat("mean with NA present, no na.rm:", mean(c(30, 40, NA)), "\n")
