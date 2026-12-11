# Partialling out (FWL): AI-generated code, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/revision_seed111_synthetic.csv")
cc <- na.omit(d)
cat("rows in file:", nrow(d), " complete rows:", nrow(cc), "\n")
rh <- resid(lm(hours ~ prior, data = cc))   # hours, prior removed
rs <- resid(lm(score ~ prior, data = cc))   # score, prior removed
cat("resid SD hours/score:", round(sd(rh), 4), round(sd(rs), 4),
    " resid corr:", round(cor(rh, rs), 4), "\n")
cat("residual-on-residual slope:", round(coef(lm(rs ~ rh))[2], 4), "\n")
adj <- lm(score ~ hours + prior, data = cc)
cat("adjusted hours coefficient:", round(coef(adj)["hours"], 4), "\n")
new <- data.frame(hours = c(4, 5), prior = 60)
cat("fitted at prior 60, hours 4 and 5:",
    round(predict(adj, newdata = new), 4), "\n")
