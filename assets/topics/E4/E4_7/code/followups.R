# AI-generated code, checked by running (R 4.3.3, base R)
# Follow-up 1: one start only, 20 seeds (R default nstart = 1)
d <- read.csv("data/students_synthetic.csv")
x <- d[, c("study_h", "sleep_h")]
w <- sapply(1:20, function(s) {
  set.seed(s); kmeans(x, centers = 3, nstart = 1)$tot.withinss
})
cat("single-start WCSS over 20 seeds: min", round(min(w), 3),
    " max", round(max(w), 3), "\n")
cat("seeds reaching 13.500:", sum(abs(w - 13.5) < 1e-6), "of 20\n")
