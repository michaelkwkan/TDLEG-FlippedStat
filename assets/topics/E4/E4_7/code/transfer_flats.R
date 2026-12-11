# AI-generated code, checked by running (R 4.3.3, base R)
d <- read.csv("data/flats_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
print(colSums(is.na(d)))
x <- d[, c("rent_hkd", "area_sqft")]
print(round(apply(x, 2, sd), 2))
set.seed(20261210)
km <- kmeans(scale(x), centers = 3, nstart = 50)  # sample sd
o <- order(tapply(x$rent_hkd, km$cluster, mean))
cat("standardised WCSS (sample sd):",
    round(km$tot.withinss, 4), "\n")
cat("sizes:", km$size[o], "\n")
print(round(cbind(rent = tapply(x$rent_hkd, km$cluster, mean),
                  area = tapply(x$area_sqft, km$cluster, mean))[o, ], 1))
