# Topic E4.2 method transfer: synthetic stations.
# AI-generated code, checked by running (R 4.3.3, base R).
d <- read.csv("data/stations_synthetic.csv")
cat("rows", nrow(d), "missing:", colSums(is.na(d)), "\n")
cat("means:", round(colMeans(d), 1), "\n")
cat("SDs (n - 1):", round(apply(d, 2, sd), 1), "\n")
cat("correlation matrix:\n"); print(round(cor(d), 2))
prof <- rbind(P = c(20000, 19000, 2, 80), Q = c(8000, 8200, 0, 45),
              R = c(21000, 15000, 3, 60))
colnames(prof) <- names(d)
Zp <- scale(prof, colMeans(d), apply(d, 2, sd))
attr(Zp, "scaled:center") <- NULL
attr(Zp, "scaled:scale") <- NULL
cat("Euclidean distances:\n"); print(round(dist(Zp), 2))
cat("Manhattan distances:\n")
print(round(dist(Zp, method = "manhattan"), 2))
cat("raw Euclidean P-Q, P-R:",
    round(c(dist(prof)[1], dist(prof)[2]), 0), "\n")
