# Choosing a test (paired commute): AI-generated, checked by running.
cat(R.version.string, "\n")
d <- read.csv("data/commute_paired_synthetic.csv")
cat("rows (pairs):", nrow(d), "missing cells:", sum(is.na(d)), "\n")
diff <- d$new_route_minutes - d$usual_minutes  # new minus usual
cat(sprintf("mean usual = %.4f  mean new = %.4f  cor = %.4f\n",
            mean(d$usual_minutes), mean(d$new_route_minutes),
            cor(d$usual_minutes, d$new_route_minutes)))
cat(sprintf("mean diff = %.4f  sd diff = %.4f  SE = %.4f\n",
            mean(diff), sd(diff), sd(diff) / sqrt(length(diff))))
fit <- t.test(d$new_route_minutes, d$usual_minutes, paired = TRUE)
cat(sprintf("Paired t: t = %.4f df = %.0f p = %.4f 95%% CI = (%.4f, %.4f)\n",
            fit$statistic, fit$parameter, fit$p.value,
            fit$conf.int[1], fit$conf.int[2]))
cat(sprintf("diff range = (%.1f, %.1f)  median diff = %.1f\n",
            min(diff), max(diff), median(diff)))
# Deliberately WRONG: unpaired. R defaults to Welch (var.equal = FALSE).
wrong <- t.test(d$new_route_minutes, d$usual_minutes)
cat(sprintf("Unpaired Welch (WRONG here): t = %.4f df = %.2f p = %.4f\n",
            wrong$statistic, wrong$parameter, wrong$p.value))
cat(sprintf("wrong 95%% CI = (%.4f, %.4f)\n",
            wrong$conf.int[1], wrong$conf.int[2]))
