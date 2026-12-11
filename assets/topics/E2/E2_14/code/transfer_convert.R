# AI-generated code, checked by running (R 4.3.3, base R only)
d <- read.csv("data/transfer_scenarios_synthetic.csv")
cat("rows:", nrow(d), " missing baseline_risk:",
    sum(is.na(d$baseline_risk)), " missing odds_ratio:",
    sum(is.na(d$odds_ratio)), "\n")
risk1 <- function(p0, OR) OR * p0 / (1 - p0 + OR * p0)
d$p1 <- risk1(d$baseline_risk, d$odds_ratio)
d$rr <- d$p1 / d$baseline_risk
d$rd_pp <- 100 * (d$p1 - d$baseline_risk)
print(round(d, 4), row.names = FALSE)
rd <- d$p1 - d$baseline_risk
cat(sprintf("sd of RDs (n - 1 denominator): %.4f\n", sd(rd)))
cat(sprintf("median RD (type 7 quantile): %.4f\n", median(rd)))
