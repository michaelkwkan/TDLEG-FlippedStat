# Feedback loop: iterate the stipulated squared-share rule (base R)
df <- read.csv("data/feedback_loop_synthetic.csv")
cat("rows:", nrow(df), " missing per column:\n")
print(colSums(is.na(df)))
a <- 0.60
cat(sprintf("round 0 attention share: %.4f\n", a))
for (t in 1:4) {
  a <- a^2 / (a^2 + (1 - a)^2)
  cat(sprintf("round %d attention share: %.4f\n", t, a))
}
cat("matches shipped rounds:",
    isTRUE(all.equal(round(c(0.60, a), 4), c(0.60, 0.9985))), "\n")
