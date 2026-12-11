# Follow-ups: one factor, varimax vs oblimin, PCA comparison.
# AI-generated code, checked by running (R 4.3.3, GPArotation).
library(GPArotation)
d <- read.csv("data/items_synthetic.csv"); R <- cor(d)
minres <- function(R, k) {
  p <- nrow(R); s <- eigen(R, symmetric = TRUE)
  L0 <- s$vectors[, 1:k] %*%
    diag(sqrt(pmax(s$values[1:k] - 0.4, 0.1)), k)
  obj <- function(v) { L <- matrix(v, p, k)
    res <- R - L %*% t(L); diag(res) <- 0; sum(res^2) }
  matrix(optim(as.vector(L0), obj, method = "BFGS",
    control = list(maxit = 1000, reltol = 1e-12))$par, p, k)
}
L1 <- minres(R, 1)
res1 <- R - (L1 %*% t(L1) + diag(1 - as.vector(L1^2)))
diag(res1) <- 0
cat("one factor: residual correlations range",
    round(min(res1), 2), "to", round(max(res1), 2), "\n")
L2 <- minres(R, 2)
cat("varimax factor correlation: 0 (forced orthogonal)\n")
rot2 <- oblimin(unclass(varimax(L2)$loadings))
P2 <- unclass(rot2$loadings); Phi2 <- rot2$Phi
for (j in 1:2) if (P2[which.max(abs(P2[, j])), j] < 0) {
  P2[, j] <- -P2[, j]; Phi2[j, ] <- -Phi2[j, ]; Phi2[, j] <- -Phi2[, j]
}
cat("oblimin factor correlation (sign-aligned):",
    round(Phi2[1, 2], 2), "\n")
ev <- eigen(R, symmetric = TRUE)$values
cat("PCA two-component share of total variance:",
    round(100 * sum(ev[1:2]) / 6, 1), "%\n")
rot <- oblimin(unclass(varimax(L2)$loadings))
P <- unclass(rot$loadings)
cat("common variance share (two-factor communalities):",
    round(100 * sum(rowSums((P %*% rot$Phi) * P)) / 6, 1), "%\n")
L3 <- unclass(varimax(minres(R, 3))$loadings)
cat("three factors: largest absolute third-factor loading:",
    round(max(abs(L3[, 3])), 2), "\n")
