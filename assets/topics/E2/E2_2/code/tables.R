cat(R.version.string, "\n")
d <- read.csv("data/e2_commute_synthetic.csv", stringsAsFactors = FALSE)
cat("rows:", nrow(d), "| missing cells:", sum(is.na(d)), "\n")
tab <- table(d$residence, factor(d$mode, levels = c("MTR", "bus", "walk")))
cat("counts (residence x mode):\n"); print(tab)
cat("row % within residence (prop.table margin = 1):\n")
print(round(100 * prop.table(tab, margin = 1), 1))
cat("column % within mode (prop.table margin = 2):\n")
print(round(100 * prop.table(tab, margin = 2), 1))
# Doubling the event column: risks and RR move, odds ratio does not.
a <- 30; b <- 170; c <- 50; e <- 150
for (k in c(1, 2)) {
  r1 <- k * a / (k * a + b); r2 <- k * c / (k * c + e)
  cat(sprintf("k=%d: risks %.3f %.3f | RR %.3f | OR %.3f\n",
              k, r1, r2, r1 / r2, (k * a * e) / (b * k * c)))
}
