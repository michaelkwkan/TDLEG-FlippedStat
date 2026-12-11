# AI-generated code, checked by running. Topic 8.2.2 practical.
# Run: Rscript code/practical_significance.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/practical_significance_synthetic.csv")
cat("rows in file:", nrow(d), "\n")  # n/missing first
cat("missing values:", sum(is.na(d)), "\n")
z <- d$effect / d$se
# pnorm default lower.tail=TRUE: double for two-sided
p_norm <- 2 * (1 - pnorm(abs(z)))  # normal (z) method
p_t <- 2 * (1 - pt(abs(z), df = d$n - 1))  # t, df=n-1
lo <- d$effect - qnorm(0.975) * d$se  # 95% normal CI
hi <- d$effect + qnorm(0.975) * d$se
for (i in seq_len(nrow(d))) {
  cat(sprintf("%s n=%d effect=%.2f se=%.2f",
              d$study[i], d$n[i], d$effect[i], d$se[i]),
      sprintf(" worthwhile=%.2f %s\n",
              d$worthwhile[i], d$unit[i]), sep = "")
  cat(sprintf("  z=%.3f p_normal=%.6f p_t=%.6f",
              z[i], p_norm[i], p_t[i]),
      sprintf(" CI=(%.3f, %.3f)\n",
              lo[i], hi[i]), sep = "")
  cat(sprintf("  CI vs 0: %s; CI vs worthwhile: %s\n",
              ifelse(lo[i] > 0, "entirely above 0", "includes 0"),
              ifelse(hi[i] < d$worthwhile[i], "entirely below",
                     ifelse(lo[i] > d$worthwhile[i],
                            "entirely above", "includes worthwhile"))))
}
