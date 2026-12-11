# AI-generated code, checked by running (R 4.3.3, base R only)
d <- read.csv("data/baseline_grid_synthetic.csv")
cat("rows:", nrow(d), " missing baseline_risk:",
    sum(is.na(d$baseline_risk)), " missing odds_ratio:",
    sum(is.na(d$odds_ratio)), "\n")
risk1 <- function(p0, OR) OR * p0 / (1 - p0 + OR * p0)
d$p1 <- risk1(d$baseline_risk, d$odds_ratio)
d$rr <- d$p1 / d$baseline_risk
d$rd_pp <- 100 * (d$p1 - d$baseline_risk)
print(round(d, 4), row.names = FALSE)
ci <- risk1(0.35, c(0.85, 2.70))  # Wald log-OR CI endpoints
cat(sprintf("at p0=0.35, Wald CI converts to p1 in (%.4f, %.4f)\n",
            ci[1], ci[2]))
cat(sprintf("risk difference in (%.2f, %+.2f) percentage points\n",
            100 * (ci[1] - 0.35), 100 * (ci[2] - 0.35)))
rd <- d$p1 - d$baseline_risk
cat(sprintf("sd of RDs (n - 1 denominator): %.4f\n", sd(rd)))
cat(sprintf("median RD (type 7 quantile): %.4f\n", median(rd)))
