# Design audit: allocation, weights, alpha, randomisation (base R)
s <- read.csv("data/strata_frame_synthetic.csv")
p <- read.csv("data/pilot_items_synthetic.csv")
cat("strata rows:", nrow(s), "pilot rows:", nrow(p),
    "missing cells:", sum(is.na(s)) + sum(is.na(p)), "\n")
s$allocation <- round(240 * s$population_Nh / sum(s$population_Nh))
s$rate <- s$respondents / s$sampled_nh
s$weight <- s$sampled_nh / s$respondents
print(round(s[, c("allocation", "respondents", "rate", "weight")], 3))
cat("response:", sum(s$respondents), "of", sum(s$sampled_nh), "=",
    round(100 * sum(s$respondents) / sum(s$sampled_nh), 1), "%\n")
X <- as.matrix(p[, c("q1", "q2", "q3", "q4", "q5")]); k <- 5
alpha <- k / (k - 1) * (1 - sum(apply(X, 2, var)) / var(rowSums(X)))
rbar <- (sum(cor(X)) - k) / (k * (k - 1))
cat("item means:", round(colMeans(X), 2), "\n")
cat(sprintf("alpha raw %.3f; mean r %.3f; alpha standardised %.3f\n",
            alpha, rbar, k * rbar / (1 + (k - 1) * rbar)))
set.seed(20261210); seq <- character(0)
for (n in s$sampled_nh) for (b in 1:(n / 4))
  seq <- c(seq, sample(c("A", "A", "B", "B")))
blocks_ok <- all(sapply(seq(1, 240, by = 4),
                        function(i) sum(seq[i:(i + 3)] == "A") == 2))
cat("assignments A/B:", sum(seq == "A"), "/", sum(seq == "B"),
    "; every block 2A/2B:", blocks_ok, "\n")
cat("first 12 assignments (reveal only after enrolment):",
    paste(seq[1:12], collapse = ""), "\n")
cat(R.version.string, "\n")
