# AI-generated code, checked by running (Rscript, base R only)
d <- read.csv("data/survey_by_year_synthetic.csv")
cat(sprintf("rows=%d invited=%d respondents=%d missing=%d\n",
            nrow(d), sum(d$invited), sum(d$respondents), sum(is.na(d))))
d$rate <- d$respondents / d$invited
d$weight <- d$pop_share / (d$respondents / sum(d$respondents))
print(round(d[, c("year", "rate", "weight")], 4), row.names = FALSE)
unw <- weighted.mean(d$support_respondents, d$respondents)
wtd <- sum(d$pop_share * d$support_respondents)
deff <- sum(d$respondents * d$weight^2) / sum(d$respondents)
neff <- sum(d$respondents) / deff
margin <- 1.96 * sqrt(wtd * (1 - wtd) / neff)  # Wald, normal approx.
cat(sprintf("unweighted=%.4f weighted=%.4f\n", unw, wtd))
cat(sprintf("DEFF_w=%.4f n_eff=%.1f margin_pp=%.4f\n", deff, neff, 100*margin))
for (gap in c(0.05, 0.10, 0.15)) {
  s <- sum(d$pop_share * (d$support_respondents - gap * (1 - d$rate)))
  cat(sprintf("sensitivity gap=%.2f support=%.4f\n", gap, s))
}
wt <- pmin(d$weight, 1.20)  # follow-up: trim weights at 1.20
cat(sprintf("trimmed=%.4f\n",
            weighted.mean(d$support_respondents, d$respondents * wt)))
cat(R.version.string, "\n")
