cat(R.version.string, "\n")
d <- read.csv("data/reminder_trial_synthetic.csv")
s <- read.csv("data/stent_trial_counts.csv")
cat("reminder rows:", nrow(d), " missing:", sum(is.na(d)),
    " n:", sum(d$missed + d$attended), "\n")
cat("stent rows:", nrow(s), " missing:", sum(is.na(s)),
    " n:", sum(s$stroke + s$no_stroke), "\n")
rd <- 30/200 - 50/200
cat(sprintf("reminder RD %.3f  NNT %.1f (baseline risk 0.25)\n",
            rd, 1 / abs(rd)))
se <- sqrt(0.15*0.85/200 + 0.25*0.75/200)
cat(sprintf("NNT 95%% CI by inverting Wald RD CI: %.1f to %.1f\n",
            1/abs(rd - 1.96*se), 1/abs(rd + 1.96*se)))
p0 <- c(0.01, 0.05, 0.10, 0.25, 0.40)      # fixed RR = 2
cat("OR at RR=2:", sprintf("%.2f", 2 * (1 - p0) / (1 - 2 * p0)), "\n")
cat(sprintf("stent RD %.4f RR %.2f OR %.2f NNH %.1f -> 13\n",
            45/224 - 28/227, (45/224)/(28/227),
            (45*199)/(179*28), 1/(45/224 - 28/227)))
print(fisher.test(matrix(c(45, 179, 28, 199), 2, byrow = TRUE)))
