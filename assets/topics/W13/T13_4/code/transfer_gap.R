# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/transfer_gap.R
d <- read.csv("data/transfer_library_synthetic.csv")
cat("rows:", nrow(d), "cols:", ncol(d), "missing:", sum(is.na(d)), "\n")
p <- d$successes / d$trials; gap <- p[1] - p[2]
se <- sqrt(p[1]*(1-p[1])/d$trials[1] + p[2]*(1-p[2])/d$trials[2])
cat(sprintf("UG: %d of %d = %.4f   PG: %d of %d = %.4f\n",
            d$successes[1], d$trials[1], p[1],
            d$successes[2], d$trials[2], p[2]))
cat(sprintf("gap UG-PG: %.4f  unpooled Wald 95%% CI: %.4f to %.4f\n",
            gap, gap - 1.96*se, gap + 1.96*se))
y <- prop.test(d$successes, d$trials)$conf.int  # Yates default
cat(sprintf("prop.test pooled + Yates: %.4f to %.4f\n", y[1], y[2]))
u <- prop.test(d$successes, d$trials, correct = FALSE)$conf.int
cat(sprintf("prop.test pooled, no Yates: %.4f to %.4f\n", u[1], u[2]))
