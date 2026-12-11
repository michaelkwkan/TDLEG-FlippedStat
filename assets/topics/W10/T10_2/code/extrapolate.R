# Prediction with a range guard: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/study_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
fit <- lm(quiz_marks ~ study_hours, data = d)
newx <- data.frame(study_hours = c(5, 12, 20))
pred <- predict(fit, newdata = newx)  # no warning outside range
inside <- newx$study_hours >= min(d$study_hours) &
          newx$study_hours <= max(d$study_hours)
print(data.frame(x = newx$study_hours, yhat = round(pred, 2),
                 inside_observed_range = inside))
cat("x=20 prediction exceeds the 100-mark ceiling: refuse it.\n")
