# EFA (not PCA): parallel analysis, minres extraction, oblimin.
# AI-generated code, checked by running (R 4.3.3, GPArotation).
library(GPArotation)
d <- read.csv("data/transport_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
cat("missing per item:", colSums(is.na(d)), "\n")
R <- cor(d)
ev <- eigen(R, symmetric = TRUE)$values
cat("eigenvalues:", round(ev, 2), "\n")
set.seed(20261210)
pa <- replicate(2000, eigen(cor(matrix(rnorm(300 * 6), 300, 6)),
                             symmetric = TRUE)$values)
pa95 <- apply(pa, 1, quantile, 0.95)
cat("parallel-analysis 95th pct:", round(pa95, 2), "\n")
cat("factors retained by parallel analysis:",
    sum(ev > pa95), "\n")
minres <- function(R, k) {
  p <- nrow(R)
  start <- eigen(R, symmetric = TRUE)
  L0 <- start$vectors[, 1:k] %*% diag(sqrt(pmax(start$values[1:k] - 0.4, 0.1)), k)
  obj <- function(v) {
    L <- matrix(v, p, k); res <- R - L %*% t(L); diag(res) <- 0
    sum(res^2)
  }
  fit <- optim(as.vector(L0), obj, method = "BFGS",
               control = list(maxit = 1000, reltol = 1e-12))
  matrix(fit$par, p, k)
}
L <- minres(R, 2)
# Oblimin from the unrotated axes stalls at a symmetric saddle
# here, so start it from the varimax orientation.
rot <- oblimin(unclass(varimax(L)$loadings))
P <- unclass(rot$loadings); Phi <- rot$Phi
ord <- order(colSums(P^2), decreasing = TRUE)
P <- P[, ord]; Phi <- Phi[ord, ord]
for (j in 1:2) if (P[which.max(abs(P[, j])), j] < 0) {
  P[, j] <- -P[, j]; Phi[j, ] <- -Phi[j, ]; Phi[, j] <- -Phi[, j]
}
cat("pattern loadings (oblimin):\n"); print(round(P, 2))
cat("factor correlation Phi[1,2]:", round(Phi[1, 2], 2), "\n")
comm <- rowSums((P %*% Phi) * P)
cat("communalities:", round(comm, 2), "\n")
cat("uniquenesses:", round(1 - comm, 2), "\n")
res <- R - (P %*% Phi %*% t(P) + diag(1 - comm)); diag(res) <- 0
cat("largest absolute residual correlation:",
    round(max(abs(res)), 3), "\n")
cat(R.version.string, "| GPArotation",
    as.character(packageVersion("GPArotation")), "\n")
