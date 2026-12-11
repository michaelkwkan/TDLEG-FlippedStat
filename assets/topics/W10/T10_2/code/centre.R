# Centring the predictor: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/study_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
f0 <- lm(quiz_marks ~ study_hours, data = d)
f5 <- lm(quiz_marks ~ I(study_hours - 5), data = d)
fm <- lm(quiz_marks ~ I(study_hours - mean(study_hours)), data = d)
cat("raw:      a =", round(coef(f0)[1], 4),
    " b =", round(coef(f0)[2], 4), "\n")
cat("centre 5: a* =", round(coef(f5)[1], 4),
    " b =", round(coef(f5)[2], 4), "\n")
cat("centre mean: a* =", round(coef(fm)[1], 4),
    " (= mean y", round(mean(d$quiz_marks), 4), ")\n")
cat("SSE identical:", round(sum(resid(f0)^2), 2),
    round(sum(resid(f5)^2), 2), "\n")
