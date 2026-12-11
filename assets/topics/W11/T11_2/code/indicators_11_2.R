# AI-generated code, checked by running (Topic 11.2, synthetic data only)
cat(R.version.string, "\n")
d <- read.csv("data/faculty_synthetic.csv")
cat("n =", nrow(d), " missing =", sum(is.na(d)), "\n")
print(table(d$faculty))
cat("default factor levels:", levels(factor(d$faculty)), "\n")
d$faculty <- relevel(factor(d$faculty), ref = "Arts")  # name the reference
m0 <- lm(score ~ faculty, data = d)                    # dummy-only model
cat("dummy-only coef:", round(coef(m0), 2),
    " R2 =", round(summary(m0)$r.squared, 3), "\n")
m1 <- lm(score ~ hours + faculty, data = d)            # adjust for hours
print(round(coef(m1), 2))  # note order: Medicine before Science
cat("with-hours SE:  ", round(coef(summary(m1))[, 2], 2),
    " R2 =", round(summary(m1)$r.squared, 3), "\n")
new <- data.frame(hours = 6, faculty = factor(
  c("Arts", "Science", "Medicine"), levels = levels(d$faculty)))
cat("predicted at hours=6:", round(predict(m1, new), 1), "\n")
V <- vcov(m1)                                          # unprinted contrast
est <- coef(m1)["facultyMedicine"] - coef(m1)["facultyScience"]
se <- sqrt(V["facultyMedicine", "facultyMedicine"] +
           V["facultyScience", "facultyScience"] -
           2 * V["facultyMedicine", "facultyScience"])
cat("Medicine - Science =", round(est, 2), " SE =", round(se, 2), "\n")
cat("residual SD by faculty:",
    round(tapply(resid(m1), d$faculty, sd), 2), "\n")
# Follow-up 1: refit with Medicine as reference; fitted values must not move
d$faculty <- relevel(d$faculty, ref = "Medicine")
m2 <- lm(score ~ hours + faculty, data = d)
cat("Medicine-ref coef:", round(coef(m2), 2),
    " max fitted diff =", round(max(abs(fitted(m2) - fitted(m1))), 10), "\n")  # ~1e-14 noise
t <- read.csv("data/tutoring_synthetic.csv")
cat("tutoring n =", nrow(t), " missing =", sum(is.na(t)),
    " tutored =", sum(t$tutored), "\n")
mi <- lm(score ~ hours * tutored, data = t)            # interaction model
cat("interaction coef:", round(coef(mi), 2),
    " R2 =", round(summary(mi)$r.squared, 3), "\n")
cat("slopes untutored/tutored:", round(coef(mi)[2], 2),
    round(coef(mi)[2] + coef(mi)[4], 2), "\n")
for (xv in c(2, 6, 8))
  cat("gap at hours =", xv, ":", round(coef(mi)[3] + coef(mi)[4] * xv, 2), "\n")
# Follow-up 2: centre hours at 6 so the tutored coef is the gap at 6 hours
t$hours_c <- t$hours - 6
mc <- lm(score ~ hours_c * tutored, data = t)
cat("centred coef:", round(coef(mc), 2), "\n")
