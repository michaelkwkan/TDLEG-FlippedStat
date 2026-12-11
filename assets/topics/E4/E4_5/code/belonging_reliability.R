# Belonging scale reliability: item analysis + Cronbach's alpha (base R)
d <- read.csv("data/belonging_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
alpha <- function(x) { C <- cov(x); k <- ncol(x)
  k / (k - 1) * (1 - sum(diag(C)) / sum(C)) }
cat(sprintf("alpha, item5 as recorded (unrecoded): %.3f\n", alpha(d)))
d$item5 <- 6 - d$item5            # reverse-worded: recode before any total
cat("item means:", round(colMeans(d), 2), "\n")
cat("item SDs:  ", round(apply(d, 2, sd), 2), "\n")
C <- cov(d); k <- ncol(d)
cat(sprintf("sum item variances %.2f, total variance %.2f\n",
            sum(diag(C)), sum(C)))
cat(sprintf("raw alpha (k = %d): %.3f\n", k, alpha(d)))
R <- cor(d); rbar <- (sum(R) - k) / (k * (k - 1))
cat(sprintf("mean inter-item r %.3f, standardised alpha %.3f\n",
            rbar, k * rbar / (1 + (k - 1) * rbar)))
citc <- sapply(1:k, function(i) cor(d[, i], rowSums(d[, -i])))
adel <- sapply(1:k, function(i) alpha(d[, -i]))
cat("corrected item-total r:", round(citc, 2), "\n")
cat("alpha if item deleted:", round(adel, 2), "\n")
cat(R.version.string, "\n")
