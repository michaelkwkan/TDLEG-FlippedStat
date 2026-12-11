# AI-generated code, checked by running (R 4.3.3, base R only)
# Debrief check for Topic 6.8; run from the topic folder.
d <- read.csv("data/helpdesk_format_synthetic.csv")
cat(sprintf("rows: %d messages: %d\n", nrow(d), sum(d$total)))
cat(sprintf("missing cells: %d\n", sum(is.na(d))))
ppv <- 0.01 * 0.90 / (0.01 * 0.90 + 0.99 * 0.05)
cat(sprintf("Item 1 P(condition|positive) = %.4f\n", ppv))
cat(sprintf("Item 4 P(X=6) Bin(20,0.3) = %.4f\n",
            dbinom(6, 20, 0.3)))
cat(sprintf("Item 5 P(X>=6) Poisson(3) = %.4f\n",
            1 - ppois(5, 3)))
cat(sprintf("Item 6 P(X>85) = %.4f, 90th pct = %.2f\n",
            1 - pnorm(85, 70, 10), qnorm(0.90, 70, 10)))
cat(sprintf("Item 7 P(T>10) Exp(mean 6) = %.4f\n", exp(-10 / 6)))
cat(sprintf("Item 8 MC SE = %.5f\n",
            sqrt(0.04 * 0.96 / 2500)))
for (i in seq_len(nrow(d))) {
  cat(sprintf("Transfer P(spam|%s) = %.4f\n",
              d$format[i], d$spam[i] / d$total[i]))
}
# Follow-up checks requested after the first run:
cat(sprintf("Follow-up natural freq: 90/(90+495) = %.4f\n",
            90 / 585))
cat(sprintf("Follow-up P(X>6) Poisson(3) = %.4f\n",
            1 - ppois(6, 3)))
cat(sprintf("Follow-up PPV if prevalence 0.10 = %.4f\n",
            0.09 / (0.09 + 0.90 * 0.05)))
