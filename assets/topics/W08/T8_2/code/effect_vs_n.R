# AI-generated code, checked by running. Topic 8.2.1 effect vs n.
# Run from this topic folder: Rscript code/effect_vs_n.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/effect_vs_n_synthetic.csv")
b <- read.csv("data/prior_posterior_synthetic.csv")
cat("rows file1:", nrow(d),
    " missing:", sum(is.na(d)), "\n")
cat("rows file2:", nrow(b),
    " missing:", sum(is.na(b)), "\n")
se <- d$sigma_points / sqrt(d$n)                  # SE = sigma/sqrt(n)
z <- d$effect_points / se
# pnorm default lower.tail=TRUE: double for two-sided
p_norm <- 2 * (1 - pnorm(abs(z)))  # normal (z) method
p_t <- 2 * (1 - pt(abs(z), df = d$n - 1))  # t, df=n-1
lo <- d$effect_points - qnorm(0.975) * se  # 95% CI
hi <- d$effect_points + qnorm(0.975) * se
for (i in seq_len(nrow(d)))
  cat(sprintf("n=%d SE=%.3f z=%.2f p_normal=%.6f",
              d$n[i], se[i], z[i], p_norm[i]),
      sprintf(" p_t=%.6f CI=(%.3f, %.3f)\n",
              p_t[i], lo[i], hi[i]), sep = "")
post <- b$power * b$prior_ha /
  (b$power * b$prior_ha +
   b$alpha * (1 - b$prior_ha))  # Bayes
for (i in seq_len(nrow(b)))
  cat(sprintf("prior=%.2f posterior=%.4f\n", b$prior_ha[i], post[i]))
