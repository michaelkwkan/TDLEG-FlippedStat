# AI-generated code, checked by running. Topic 8.3.3 Cohen's d.
# Run from this topic folder: Rscript code/cohen_d.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/cohen_d_scores_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")                    # n/missing first
cat("missing scores (coded -999):", sum(d$score_marks == -999), "\n")
d$score_marks[d$score_marks == -999] <- NA
a <- na.omit(d$score_marks[d$group == "A"]); b <- na.omit(d$score_marks[d$group == "B"])
cat("analysed n: A =", length(a), " B =", length(b), "\n")
cat(sprintf("means: A = %.3f  B = %.3f  raw difference = %.3f marks\n",
            mean(a), mean(b), mean(a) - mean(b)))
cat(sprintf("SDs (sample, ddof=1): A = %.3f  B = %.3f\n", sd(a), sd(b)))
sp <- sqrt(((length(a)-1)*var(a) + (length(b)-1)*var(b)) /
           (length(a) + length(b) - 2))                # pooled SD standardiser
dval <- (mean(a) - mean(b)) / sp
cat(sprintf("pooled SD = %.3f  Cohen d = %.4f\n", sp, dval))
df <- length(a) + length(b) - 2
cat(sprintf("Hedges g = %.4f (small-sample correction)\n",
            dval * (1 - 3/(4*df - 1))))
se_d <- sqrt(80/1600 + dval^2/(2*df))                  # normal-approx SE for d
cat(sprintf("approx 95%% CI for d (normal approx): (%.4f, %.4f)\n",
            dval - qnorm(0.975)*se_d, dval + qnorm(0.975)*se_d))
cat(sprintf("P(random A beats random B) = %.4f if normal, equal SD\n",
            pnorm(dval/sqrt(2))))
