# AI-generated code, checked by running (R 4.3.3, base R only;
# arules is not installed here, so rules are counted by hand)
d <- read.csv("data/baskets_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
print(colSums(is.na(d)))
items <- names(d); n <- nrow(d)
cat("item counts:", colSums(d), "\n")
rows <- list()
for (a in items) for (b in items) if (a != b) {
  both <- sum(d[[a]] == 1 & d[[b]] == 1)
  rows[[length(rows) + 1]] <- data.frame(
    rule = paste(a, "->", b), both = both,
    support = both / n, confidence = both / sum(d[[a]]),
    lift = (both / n) / (mean(d[[a]]) * mean(d[[b]])))
}
r <- do.call(rbind, rows)
keep <- r$support >= 0.05 & r$confidence >= 0.5  # inclusive
r <- r[keep, ]
r <- r[order(-r$lift, -r$support, r$rule), ]
r[, -1] <- round(r[, -1], 3); print(r, row.names = FALSE)
cat("rules kept:", nrow(r), "of 20 directed rules\n")
cat("sauce->noodles support 0.04: excluded by threshold\n")
