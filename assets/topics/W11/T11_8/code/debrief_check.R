# AI-generated code, checked by running (R 4.3.3, base R).
# No randomness, so no seed is needed. Run from the topic folder.
cat(R.version.string, "\n")
d <- read.csv("data/exam_practice_synthetic.csv")
cat(sprintf("rows read: %d\n", nrow(d)))
d$score[d$score == -999] <- NA   # -999 is the missing code, not a score
cat(sprintf("missing score: %d; complete rows: %d\n",
            sum(is.na(d$score)), sum(complete.cases(d))))
crude <- lm(score ~ hours, data = d)          # lm drops NA rows by default
adj <- lm(score ~ hours + prior, data = d)    # same complete rows
s <- summary(adj)
cat(sprintf("crude hours slope: %.4f (SE %.4f)\n",
            coef(crude)["hours"], summary(crude)$coefficients["hours", 2]))
cat(sprintf("adjusted hours slope: %.4f (SE %.4f)\n",
            coef(adj)["hours"], s$coefficients["hours", 2]))
cat(sprintf("prior coefficient: %.4f (SE %.4f)\n",
            coef(adj)["prior"], s$coefficients["prior", 2]))
ci <- confint(adj, "hours", level = 0.95)     # t interval, df = 50
cat(sprintf("95%% t interval (df %d): %.4f to %.4f\n",
            adj$df.residual, ci[1], ci[2]))
cat(sprintf("R2 %.4f; adjusted R2 %.4f; residual SD %.4f (n-p = %d)\n",
            s$r.squared, s$adj.r.squared, s$sigma, adj$df.residual))
cc <- d[complete.cases(d), ]
cat(sprintf("corr(hours, prior) %.4f; VIF(hours) %.4f\n",
            cor(cc$hours, cc$prior), 1 / (1 - cor(cc$hours, cc$prior)^2)))
cat(sprintf("max |std resid| %.4f; max leverage %.4f; guide 2p/n %.4f\n",
            max(abs(rstandard(adj))), max(hatvalues(adj)), 2 * 3 / nrow(cc)))
