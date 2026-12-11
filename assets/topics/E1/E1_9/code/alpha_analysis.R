# Internal consistency: Cronbach alpha (base R)
d <- read.csv("data/confidence_items_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
items <- d[, paste0("item", 1:5)]
items$item6 <- 6 - d$item6_reverse_raw  # recode reverse item
alpha_stats <- function(X) {
  k <- ncol(X); C <- cov(X)  # cov divides by n - 1
  raw <- k / (k - 1) * (1 - sum(diag(C)) / sum(C))
  R <- cor(X); rbar <- (sum(R) - k) / (k * (k - 1))
  c(k = k, rbar = rbar, raw = raw,
    std = k * rbar / (1 + (k - 1) * rbar))
}
print(round(alpha_stats(items), 3))
cat("item means:", round(colMeans(items), 2), "\n")
cat("item sds:", round(apply(items, 2, sd), 2), "\n")
forgotten <- d[, c(paste0("item", 1:5), "item6_reverse_raw")]
cat("forgotten recoding:\n")
print(round(alpha_stats(forgotten), 3))
odd <- rowSums(items[, c(1, 3, 5)])
even <- rowSums(items[, c(2, 4, 6)])
r_hh <- cor(odd, even)
cat(sprintf("split-half r = %.3f, Spearman-Brown %.3f\n",
            r_hh, 2 * r_hh / (1 + r_hh)))
cat(R.version.string, "\n")
