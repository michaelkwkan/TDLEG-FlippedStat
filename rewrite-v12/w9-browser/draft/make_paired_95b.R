set.seed(1)
found <- FALSE
for (s in 9501:9900) {
  set.seed(s)
  before <- round(rnorm(20, mean = 62, sd = 9))
  diff <- round(rnorm(20, mean = 3.0, sd = 2.5))
  after <- before + diff
  w <- t.test(after, before, var.equal = FALSE)
  p <- t.test(after, before, paired = TRUE)
  if (w$p.value > 0.305 && w$p.value < 0.315 && p$p.value < 0.001) {
    cat("seed:", s, " Welch p:", w$p.value, " paired p:", p$p.value, "\n")
    cat("mean diff:", mean(diff), " SD diff:", sd(diff), " cor:", cor(before, after), "\n")
    print(p)
    df <- data.frame(student = 1:20, before = before, after = after, diff = after - before)
    write.csv(df, "paired_before_after_95.csv", row.names = FALSE)
    found <- TRUE
    break
  }
}
if (!found) cat("NO SEED FOUND in range\n")
