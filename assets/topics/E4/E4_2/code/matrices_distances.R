# Topic E4.2: covariance/correlation matrices, standardisation, distances.
# AI-generated code, checked by running (R 4.3.3, base R).
d <- read.csv("data/neighbourhoods_synthetic.csv")
cat("rows", nrow(d), "cols", ncol(d), "\n")
cat("missing per column:", colSums(is.na(d)), "\n")
cat("means:", round(colMeans(d), 2), "\n")
cat("SDs (n - 1):", round(apply(d, 2, sd), 3), "\n")
cat("covariance matrix:\n"); print(round(cov(d), 2))
cat("correlation matrix:\n"); print(round(cor(d), 2))
cat("z for rent = 20:", round((20 - mean(d$rent)) / sd(d$rent), 2), "\n")
prof <- rbind(A = c(18, 30, 20, 15), B = c(15, 45, 12, 25),
              C = c(17, 32, 9, 30))
colnames(prof) <- names(d)  # defined profiles, not data rows
Zp <- scale(prof, colMeans(d), apply(d, 2, sd))
attr(Zp, "scaled:center") <- NULL
attr(Zp, "scaled:scale") <- NULL
cat("standardised profiles:\n"); print(round(Zp, 2))
cat("Euclidean distances:\n"); print(round(dist(Zp), 2))
cat("Manhattan distances:\n")
print(round(dist(Zp, method = "manhattan"), 2))
cat("raw Euclidean A-B, A-C:",
    round(c(dist(prof)[1], dist(prof)[2]), 2), "\n")
cat("Mahalanobis A-B:",
    round(sqrt(mahalanobis(Zp[2, ], Zp[1, ], cor(d))), 2), "\n")
za <- Zp[1, ]; zb <- Zp[2, ]
cat("cosine(zA, zB):",
    round(sum(za * zb) / sqrt(sum(za^2) * sum(zb^2)), 3), "\n")
# Default check: sd() divides by n - 1; the population SD divides by n.
cat("rent SD n-1 vs n:", round(sd(d$rent), 3),
    round(sqrt(mean((d$rent - mean(d$rent))^2)), 3), "\n")
