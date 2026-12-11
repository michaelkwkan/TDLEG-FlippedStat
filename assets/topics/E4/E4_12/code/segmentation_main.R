d <- read.csv("data/customers_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
z <- scale(d)  # centre, divide by SD (n - 1 divisor)
set.seed(412)
fit <- kmeans(z, centers = 3, nstart = 20, algorithm = "Lloyd", iter.max = 100)
ord <- order(tapply(d$spend_hkd, fit$cluster, mean))
lab <- match(fit$cluster, ord)  # A, B, C by mean spend
for (j in 1:3) {
  x <- d[lab == j, ]
  cat(sprintf("segment %s n=%d spend %.0f (SD %.0f) visits %.1f (SD %.1f) items %.1f (SD %.1f)\n",
      LETTERS[j], nrow(x), mean(x$spend_hkd), sd(x$spend_hkd),
      mean(x$visits), sd(x$visits), mean(x$items), sd(x$items)))
}
sil <- cluster::silhouette(lab, dist(z))
cat(sprintf("WCSS %.1f mean silhouette %.3f\n",
            fit$tot.withinss, mean(sil[, "sil_width"])))
cat(R.version.string, " cluster", as.character(packageVersion("cluster")), "\n")
