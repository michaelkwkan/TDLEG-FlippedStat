# Loyalty audit: stability of a k = 3 partition (base R + cluster)
d <- read.csv("data/loyalty_synthetic.csv")
cat("rows:", nrow(d), "missing cells:", sum(is.na(d)), "\n")
cat(sprintf("means %.2f %.2f  SDs %.2f %.2f  corr %.3f\n",
            mean(d$spend_hkd), mean(d$visits_per_month),
            sd(d$spend_hkd), sd(d$visits_per_month), cor(d)[1, 2]))
z <- scale(d)  # centre, divide by SD (n - 1 divisor)
ari <- function(a, b) {  # adjusted Rand index, by definition
  ct <- table(a, b); n <- length(a); c2 <- function(m) m*(m-1)/2
  sij <- sum(c2(ct)); sa <- sum(c2(rowSums(ct)))
  sb <- sum(c2(colSums(ct))); ex <- sa * sb / c2(n)
  (sij - ex) / ((sa + sb) / 2 - ex) }
set.seed(413)
best <- kmeans(z, 3, nstart = 50, algorithm = "Lloyd", iter.max = 100)
sil <- cluster::silhouette(best$cluster, dist(z))
cat("k=3 sizes", sort(best$size, decreasing = TRUE),
    sprintf("WCSS %.1f silhouette %.3f\n",
            best$tot.withinss, mean(sil[, 3])))
set.seed(413); labs <- list(); ws <- numeric(10)
for (s in 1:10) {  # single starts from random initial rows
  km <- kmeans(z, z[sample(150, 3), ], nstart = 1,
               algorithm = "Lloyd", iter.max = 100)
  labs[[s]] <- km$cluster; ws[s] <- km$tot.withinss }
pair <- combn(10, 2, function(i) ari(labs[[i[1]]], labs[[i[2]]]))
cat(sprintf("10 single starts: ARI min %.3f median %.3f max %.3f\n",
            min(pair), median(pair), max(pair)))
cat(sprintf("single-start WCSS %.1f to %.1f\n", min(ws), max(ws)))
set.seed(413)
raw <- kmeans(d, 3, nstart = 50, algorithm = "Lloyd", iter.max = 100)
cat(sprintf("ARI raw vs standardised %.3f\n",
            ari(best$cluster, raw$cluster)))
sweep <- lapply(1:5, function(k) { set.seed(413)
  kmeans(z, k, nstart = 50, algorithm = "Lloyd", iter.max = 100) })
cat("WCSS k=1..5:", sprintf("%.1f", sapply(sweep,
    function(m) m$tot.withinss)), "\n")
cat("silhouette k=2..5:", sprintf("%.3f", sapply(sweep[-1],
    function(m) mean(cluster::silhouette(m$cluster, dist(z))[, 3]))), "\n")
cat(R.version.string, "\n")
