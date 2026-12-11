# 4.3.2 When/why: zeros, added constants, doubling (base R)
cat(R.version.string, "\n")
d <- read.csv("data/returns_synthetic.csv")
x <- d$returns_per_day
cat(sprintf("rows=%d missing=%d valid n=%d zeros=%d (%.1f%%)\n",
            nrow(d), sum(is.na(x)), sum(!is.na(x)), sum(x==0), 100*mean(x==0)))
cat(sprintf("returns: mean=%.2f median=%.1f max=%d\n", mean(x), median(x), max(x)))
cat(sprintf("sqrt: mean=%.4f median=%.4f (sqrt(0)=0, zeros allowed)\n",
            mean(sqrt(x)), median(sqrt(x))))
for (cc in c(0.1, 1, 10)) {
  gap <- log10(10+cc) - log10(0+cc)
  cat(sprintf("c=%g: log10 gap 0 vs 10 = %.3f; mean log10(x+c)=%.4f\n",
              cc, gap, mean(log10(x+cc))))
}
cells <- c(3, 6, 12, 24, 48)  # synthetic colony, thousand cells, hourly
cat("colony log2:", paste(sprintf("%.3f", log2(cells)), collapse=","), "\n")
cat("colony log2 steps:", paste(sprintf("%.3f", diff(log2(cells))), collapse=","), "\n")
