# AI-generated code, checked by running (R 4.3.3, base R stats)
d <- read.csv("data/transfer_districts_synthetic.csv")
cat("n =", nrow(d), " missing =", sum(is.na(d)), "\n")
x <- scale(d[, c("rent_hkd", "commute_min", "green_pct")])
hc <- hclust(dist(x), method = "ward.D2")
cat("ward.D2 heights:", round(hc$height, 3), "\n")
cat("k=3 membership:", cutree(hc, k = 3), "\n")
cat("default complete heights:",
    round(hclust(dist(x))$height, 3), "\n")
