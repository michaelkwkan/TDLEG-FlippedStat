# Commute survey design: allocation, DEFF, sample size (base R)
d <- read.csv("data/commute_strata_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("shares sum:", sum(d$share), "\n")
W <- d$share; mu <- d$mean_min; s <- d$sd_min; n <- 400
wmean <- sum(W * mu)
within <- sum(W * s^2); between <- sum(W * (mu - wmean)^2)
cat(sprintf("weighted mean %.2f, within %.1f, between %.1f\n",
            wmean, within, between))
cat(sprintf("SRS SE %.3f\n", sqrt((within + between) / n)))
prop_n <- round(n * W)
prop_var <- sum(W^2 * s^2 / prop_n)
cat("proportional n:", prop_n, sprintf("SE %.3f\n", sqrt(prop_var)))
ney_n <- round(n * W * s / sum(W * s))
cat("Neyman n:", ney_n, sprintf("SE %.3f\n", sum(W * s) / sqrt(n)))
cat(sprintf("unweighted mean (rounded Neyman n) %.2f\n",
            sum(ney_n * mu) / n))
deff <- 1 + (20 - 1) * 0.05
cat(sprintf("DEFF (m=20, rho=0.05) %.2f, n_eff %.1f\n", deff, n / deff))
n0 <- 1.96^2 * 0.25 / 0.03^2
r1 <- ceiling(n0 / (1 + (n0 - 1) / 12000))
r2 <- ceiling(r1 * deff); inv <- ceiling(r2 / 0.70)
cat(sprintf("n0 %.1f, after FPC %d, after DEFF %d, invitations %d\n",
            n0, r1, r2, inv))
cat(R.version.string, "\n")
