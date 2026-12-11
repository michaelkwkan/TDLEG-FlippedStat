d <- read.csv("data/customers_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
z <- scale(d)
ari <- function(a, b) {  # adjusted Rand index, pair-count form
  n <- length(a); ct <- table(a, b); c2 <- function(m) m * (m - 1) / 2
  s <- sum(c2(ct)); sa <- sum(c2(rowSums(ct))); sb <- sum(c2(colSums(ct)))
  (s - sa * sb / c2(n)) / ((sa + sb) / 2 - sa * sb / c2(n)) }
set.seed(412)
main <- kmeans(z, 3, nstart = 20, algorithm = "Lloyd", iter.max = 100)$cluster
for (s in c(412, 1, 2, 3, 4)) { set.seed(s)
  lab <- kmeans(z, 3, nstart = 20, algorithm = "Lloyd", iter.max = 100)$cluster
  cat(sprintf("seed %d best-of-20 ARI vs main %.3f\n", s, ari(lab, main))) }
set.seed(412)
raw <- kmeans(d, 3, nstart = 20, algorithm = "Lloyd", iter.max = 100)
cat("raw-units sizes:", sort(raw$size), sprintf(
    " ARI vs standardised %.3f\n", ari(raw$cluster, main)))
for (k in 2:4) { set.seed(412)
  f <- kmeans(z, k, nstart = 20, algorithm = "Lloyd", iter.max = 100)
  sil <- cluster::silhouette(f$cluster, dist(z))
  cat(sprintf("k=%d WCSS %.1f mean silhouette %.3f\n", k,
              f$tot.withinss, mean(sil[, "sil_width"]))) }
cat(R.version.string, " cluster", as.character(packageVersion("cluster")), "\n")
