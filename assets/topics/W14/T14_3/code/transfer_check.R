# AI-generated code, checked by running (R 4.3.3, base R).
# Method-transfer exercise: synthetic bridge file, same workflow.
d <- read.csv("data/transfer_bridges_synthetic.csv")
cat("rows in file:", nrow(d), "\n")
cat("missing defects/inspections/age:", sum(is.na(d$defects)),
    sum(is.na(d$inspections)), sum(is.na(d$age)), "\n")
cc <- d[complete.cases(d), ]
cat("complete rows analysed:", nrow(cc), "\n")
crude <- lm(defects ~ inspections, data = cc)
fit <- lm(defects ~ inspections + age, data = cc)
s <- summary(fit)$coefficients
ci <- confint(fit, "inspections")
cat(sprintf("crude slope: %.3f (SE %.3f)\n", coef(crude)["inspections"],
            summary(crude)$coefficients["inspections", "Std. Error"]))
cat(sprintf("adjusted slope: %.3f (SE %.3f) t = %.2f df = %d\n",
            s["inspections", "Estimate"], s["inspections", "Std. Error"],
            s["inspections", "t value"], fit$df.residual))
cat(sprintf("95%% t CI: (%.2f, %.2f)  p = %.2g\n",
            ci[1], ci[2], s["inspections", "Pr(>|t|)"]))
cat(sprintf("age coef: %.3f  R-squared: %.3f\n",
            s["age", "Estimate"], summary(fit)$r.squared))
