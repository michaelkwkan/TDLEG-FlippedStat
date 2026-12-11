# AI-generated code, checked by running (R 4.3.3, base R stats)
d <- read.csv("data/hclust_students_synthetic.csv")
cat("n =", nrow(d), " missing =", sum(is.na(d)), "\n")
x <- d[, c("study_h", "sleep_h")]
rownames(x) <- d$student
hc <- hclust(dist(x), method = "average")
cat("average heights:", round(hc$height, 3), "\n")
cat("k=3 membership:", cutree(hc, k = 3), "\n")
cat("default complete heights:",
    round(hclust(dist(x))$height, 3), "\n")
cat("single heights:",
    round(hclust(dist(x), method = "single")$height, 3), "\n")
cat("ward.D2 heights:",
    round(hclust(dist(x), method = "ward.D2")$height, 3), "\n")
cat("standardised average heights:",
    round(hclust(dist(scale(x)), method = "average")$height, 3), "\n")
