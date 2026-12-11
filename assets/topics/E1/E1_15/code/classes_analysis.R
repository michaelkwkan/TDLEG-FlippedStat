# Four classrooms: cluster-level analysis (base R)
d <- read.csv("data/students_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " classes:", length(unique(d$class_id)), "\n")
cm <- aggregate(score ~ class_id + arm, data = d, mean)
cat(sprintf("class means: T1 %.0f, T2 %.0f, C1 %.0f, C2 %.0f\n",
            cm$score[cm$class_id == "T1"], cm$score[cm$class_id == "T2"],
            cm$score[cm$class_id == "C1"], cm$score[cm$class_id == "C2"]))
trt <- cm$score[cm$arm == "new"]      # class means: the randomised unit
ctl <- cm$score[cm$arm == "control"]
cat(sprintf("arm means of class means: new %.1f, control %.1f, diff %.1f\n",
            mean(trt), mean(ctl), mean(trt) - mean(ctl)))
# WRONG UNIT, for audit only: pooled t-test on 40 student rows
s_trt <- d$score[d$arm == "new"]; s_ctl <- d$score[d$arm == "control"]
naive <- t.test(s_trt, s_ctl, var.equal = TRUE)
cat(sprintf("naive student-level (WRONG): t = %.2f, df = %.0f, p = %.2e\n",
            naive$statistic, naive$parameter, naive$p.value))
# Cluster level: pooled-variance t-test on 2 vs 2 class means
pool <- t.test(trt, ctl, var.equal = TRUE)
cat(sprintf("cluster pooled: t = %.2f, df = %.0f, p = %.3f, 95%% CI (%.2f, %.2f)\n",
            pool$statistic, pool$parameter, pool$p.value,
            pool$conf.int[1], pool$conf.int[2]))
# R default is Welch (var.equal = FALSE); here it coincides
welch <- t.test(trt, ctl)
cat(sprintf("cluster Welch (R default): t = %.2f, df = %.2f, p = %.3f\n",
            welch$statistic, welch$parameter, welch$p.value))
# Randomisation inference: all 6 assignments of 2 of 4 classes
vals <- c(trt, ctl)
# differences from sums, so tied class means cannot break the enumeration
diffs <- combn(vals, 2, function(c) sum(c) / 2 - (sum(vals) - sum(c)) / 2)
cat("randomisation diffs:", sort(diffs), "\n")
cat(sprintf("randomisation two-sided p = %.3f\n",
            mean(abs(diffs) >= abs(mean(trt) - mean(ctl)))))
rho <- c(0, 0.10, 0.25, 0.50)
cat("ICC/DE/effective n:",
    paste(sprintf("%.2f/%.2f/%.1f", rho, 1 + 9 * rho, 40 / (1 + 9 * rho)),
          collapse = "  "), "\n")
cat(R.version.string, "\n")
