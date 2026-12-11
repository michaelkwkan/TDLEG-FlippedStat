# AI-generated code, checked by running (R 4.3.3, cluster 2.1.6)
# Follow-up 1: halved noise. Follow-up 2: standardised
# silhouette. Follow-up 3: individual silhouette widths.
library(cluster)
d <- read.csv("data/students_synthetic.csv")
x <- as.matrix(d[, c("study_h", "sleep_h")])
set.seed(20261210)
km <- kmeans(x, centers = 3, nstart = 50)
lab <- match(km$cluster, order(km$centers[, "study_h"]))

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
starts <- list(c(1, 5, 9), c(2, 6, 10),
               c(3, 7, 11), c(4, 8, 12))
for (r in 1:200) {
  draws <- rnorm(24)
  P <- x + cbind(draws[seq(1, 24, 2)] * 0.75,
                 draws[seq(2, 24, 2)] * 0.2)
  cands <- lapply(starts, function(st) lloyd(P, st))
  refit <- cands[[which.min(sapply(cands,
                            function(z) z$wcss))]]$lab
  agree[r] <- mean((lab[pairs[1, ]] == lab[pairs[2, ]]) ==
                   (refit[pairs[1, ]] == refit[pairs[2, ]]))
}
cat("halved noise stability (mean, 20th smallest,",
    "exact rate):", round(mean(agree), 3),
    round(sort(agree)[20], 3),
    round(mean(agree == 1), 3), "\n")
z <- scale(x)  # sample sd
cat("standardised mean silhouette (sample sd):",
    round(summary(silhouette(lab, dist(z)))$avg.width, 3),
    "\n")
s <- silhouette(lab, dist(x))[, "sil_width"]
cat("individual s by student_id:", round(s, 3), "\n")
cat("smallest s: student", which.min(s),
    "cluster", lab[which.min(s)],
    "s =", round(min(s), 3), "\n")
