# AI-generated code, checked by running (R 4.3.3, cluster 2.1.6)
library(cluster)
d <- read.csv("data/shops_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
print(colSums(is.na(d)))
x <- as.matrix(d[, c("footfall_day", "rent_hkd")])
z <- scale(x)  # sample sd
fits <- list()
for (k in 2:4) {
  set.seed(20261210)
  km <- kmeans(z, centers = k, nstart = 50)
  fits[[as.character(k)]] <- km
  sil <- silhouette(km$cluster, dist(z))
  cat("k =", k, " mean silhouette:",
      round(summary(sil)$avg.width, 3),
      " sizes:", sort(km$size), "\n")
}
km <- fits[["3"]]
centres <- t(sapply(1:3, function(c)
  colMeans(x[km$cluster == c, , drop = FALSE])))
order_c <- order(centres[, 1])
lab <- match(km$cluster, order_c)
cat("k = 3 sizes:", tabulate(lab), "\n")
cat("k = 3 centres (footfall, rent HKD):\n")
print(round(centres[order_c, ], 0))
s <- silhouette(lab, dist(z))[, "sil_width"]
cat("k = 3 per-cluster mean silhouettes:",
    round(tapply(s, lab, mean), 3), "\n")
cat("k = 3 individual s range:",
    round(min(s), 3), "to", round(max(s), 3), "\n")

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

set.seed(11)
pairs <- combn(15, 2)
agree <- numeric(200)
starts <- list(c(1, 6, 11), c(2, 7, 12), c(3, 8, 13),
               c(4, 9, 14), c(5, 10, 15))
for (r in 1:200) {
  draws <- rnorm(30)
  P <- x + cbind(draws[seq(1, 30, 2)] * 140,
                 draws[seq(2, 30, 2)] * 5000)
  zp <- scale(P)  # refit scaling inside the repetition
  cands <- lapply(starts, function(st) lloyd(zp, st))
  refit <- cands[[which.min(sapply(cands,
                            function(z) z$wcss))]]$lab
  agree[r] <- mean((lab[pairs[1, ]] == lab[pairs[2, ]]) ==
                   (refit[pairs[1, ]] == refit[pairs[2, ]]))
}
cat("stability (mean, 20th smallest, exact rate):",
    round(mean(agree), 3), round(sort(agree)[20], 3),
    round(mean(agree == 1), 3), "\n")
