# AI-generated code, checked by running (R 4.3.3, base R)
d <- read.csv("data/students_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
print(colSums(is.na(d)))
x <- d[, c("study_h", "sleep_h")]  # raw hours, as prompted
print(round(apply(x, 2, sd), 4))   # sample sd, for scale check
set.seed(20261210)
for (k in 1:6) {
  km <- kmeans(x, centers = k, nstart = 50)
  cat("k =", k, " WCSS =", round(km$tot.withinss, 3), "\n")
}
set.seed(20261210)
km <- kmeans(x, centers = 3, nstart = 50)
o <- order(km$centers[, "study_h"])
cat("k = 3 sizes:", km$size[o], "\n")
cat("k = 3 WCSS:", round(km$tot.withinss, 3), "\n")
print(round(km$centers[o, ], 2))
# sensitivity: standardised (R scale uses the sample sd)
set.seed(20261210)
kmz <- kmeans(scale(x), centers = 3, nstart = 50)
cat("standardised WCSS (sample sd):",
    round(kmz$tot.withinss, 4), " sizes:", sort(kmz$size), "\n")
