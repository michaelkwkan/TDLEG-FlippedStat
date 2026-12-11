# AI-generated code, checked by running (R 4.3.3, base R only).
d <- read.csv("data/transfer_athletes_synthetic.csv")
cat("rows:", nrow(d), "\n"); print(colSums(is.na(d)))
cc <- d[complete.cases(d), ]
cat("complete cases:", nrow(cc), "\n")
report <- function(label, fit) {
  ci <- confint(fit)["hours", ]
  cat(sprintf("%-22s hours %5.2f (95%% CI %.2f to %.2f) coach %.2f n=%d\n",
              label, coef(fit)["hours"], ci[1], ci[2],
              coef(fit)["coach"], nobs(fit)))
}
fit <- lm(performance ~ hours + baseline + coach, data = cc)
report("primary", fit)
ry <- residuals(lm(performance ~ baseline + coach, data = cc))
rh <- residuals(lm(hours ~ baseline + coach, data = cc))
cat(sprintf("FWL residual-on-residual slope: %.4f\n",
            coef(lm(ry ~ rh - 1))))
imp <- d[!is.na(d$performance), ]
imp$hours[is.na(imp$hours)] <- mean(d$hours, na.rm = TRUE)
report("mean-impute hours",
       lm(performance ~ hours + baseline + coach, data = imp))
k <- which.max(abs(rstandard(fit)))
report("drop flagged row",
       lm(performance ~ hours + baseline + coach, data = cc[-k, ]))
f2 <- lm(performance ~ hours + baseline, data = cc)
cat(sprintf("%-22s hours %5.2f (95%% CI %.2f to %.2f) n=%d\n",
            "drop coaching", coef(f2)["hours"],
            confint(f2)["hours", 1], confint(f2)["hours", 2], nobs(f2)))
med <- median(cc$baseline)
cat(sprintf("complete-case median baseline: %.1f\n", med))
report("baseline below median",
       lm(performance ~ hours + baseline + coach,
          data = cc[cc$baseline < med, ]))
report("baseline at/above median",
       lm(performance ~ hours + baseline + coach,
          data = cc[cc$baseline >= med, ]))
