# AI-generated code, checked by running (R 4.3.3, cluster 2.1.6)
library(cluster)
d <- read.csv("data/students_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
print(colSums(is.na(d)))
x <- as.matrix(d[, c("study_h", "sleep_h")])  # raw hours
fits <- list()
for (k in 2:4) {
  set.seed(20261210)
  km <- kmeans(x, centers = k, nstart = 50)
  fits[[as.character(k)]] <- km
  sil <- silhouette(km$cluster, dist(x))
  cat("k =", k, " mean silhouette:",
      round(summary(sil)$avg.width, 3),
      " sizes:", sort(km$size), "\n")
}
km <- fits[["3"]]
lab <- match(km$cluster, order(km$centers[, "study_h"]))
s <- silhouette(lab, dist(x))[, "sil_width"]
cat("k = 3 per-cluster mean silhouettes:",
    round(tapply(s, lab, mean), 3), "\n")
cat("k = 3 individual s range:",
    round(min(s), 3), "to", round(max(s), 3), "\n")
D <- as.matrix(dist(x))
i <- 7  # student_id 7
a <- mean(D[i, lab == lab[i] & seq_len(12) != i])
b <- min(sapply(setdiff(1:3, lab[i]),
                function(c) mean(D[i, lab == c])))
cat("student 7: a =", round(a, 3), " b =", round(b, 3),
    " s =", round((b - a) / max(a, b), 3), "\n")
lloyd <- function(P, starts) {
  cen <- P[starts, , drop = FALSE]
  for (iter in 1:100) {
    dist2 <- sapply(1:3, function(c)
      rowSums(sweep(P, 2, cen[c, ])^2))
    new_lab <- max.col(-dist2, ties.method = "first")
    new_cen <- t(sapply(1:3, function(c)
      if (any(new_lab == c))
        colMeans(P[new_lab == c, , drop = FALSE])
      else cen[c, ]))
    if (isTRUE(all.equal(new_cen, cen))) {
      cen <- new_cen; break
    }
    cen <- new_cen
  }
  list(lab = new_lab, wcss = sum((P - cen[new_lab, ])^2))
}
set.seed(7)
pairs <- combn(12, 2)
agree <- numeric(200)
starts <- list(c(1,5,9), c(2,6,10), c(3,7,11), c(4,8,12))
for (r in 1:200) {
  draws <- rnorm(24)  # study, sleep, study, sleep, ...
  P <- x + cbind(draws[seq(1, 24, 2)] * 1.5,
                 draws[seq(2, 24, 2)] * 0.4)
  cands <- lapply(starts, function(st) lloyd(P, st))
  refit <- cands[[which.min(sapply(cands,
                            function(z) z$wcss))]]$lab
  agree[r] <- mean((lab[pairs[1, ]] == lab[pairs[2, ]]) ==
                   (refit[pairs[1, ]] == refit[pairs[2, ]]))
}
cat("stability (mean, 20th smallest, exact rate):",
    round(mean(agree), 3), round(sort(agree)[20], 3),
    round(mean(agree == 1), 3), "\n")
