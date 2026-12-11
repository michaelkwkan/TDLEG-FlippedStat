# AI-generated code, checked by running (R 4.3.3, base R).
# Run from the topic folder. No randomness, so no seed is needed.
d <- read.csv("data/classrooms_synthetic.csv")
g <- read.csv("data/gain_summary_synthetic.csv")
cat("rows classrooms", nrow(d), "missing", sum(is.na(d)), "\n")
cat("rows gain summary", nrow(g), "missing", sum(is.na(g)), "\n")
prog <- d$class_mean[d$arm == "programme"]
ctrl <- d$class_mean[d$arm == "control"]
cat(sprintf("programme mean %.4f control mean %.4f diff %.4f\n",
            mean(prog), mean(ctrl), mean(prog) - mean(ctrl)))
# Pooled two-sample t on class means (the assignment unit).
pool <- t.test(prog, ctrl, var.equal = TRUE)
cat(sprintf("pooled t %.4f df %.4f p %.4f\n",
            pool$statistic, pool$parameter, pool$p.value))
# R default is Welch; here it coincides (equal n, equal variances).
welch <- t.test(prog, ctrl)
cat(sprintf("Welch (R default) t %.4f df %.4f p %.4f\n",
            welch$statistic, welch$parameter, welch$p.value))
# Exact randomisation test: all choose(4, 2) = 6 assignments.
vals <- d$class_mean; obs <- abs(mean(prog) - mean(ctrl))
diffs <- combn(4, 2, function(i) abs(mean(vals[i]) - mean(vals[-i])))
cat(sprintf("randomisation p %.4f of %d assignments\n",
            mean(diffs >= obs - 1e-9), length(diffs)))
# Item checks from the debrief.
cat(sprintf("allocation %.0f fwer %.4f deff %.2f eff_n %.1f\n",
            300 / 1200 * 240, 1 - 0.95^5, 1 + 9 * 0.10, 240 / 1.9))
cat(sprintf("bonferroni %.2f response %.3f\n",
            min(1, 10 * 0.03), 168 / 240))
# Gain interval: one-sample t interval from the summary row.
se <- g$sd_gain / sqrt(g$completers)
crit <- qt(0.975, df = g$completers - 1)
cat(sprintf("completion %.4f se %.4f crit %.4f\n",
            g$completers / g$starters, se, crit))
cat(sprintf("gain CI (%.4f, %.4f) implied cluster SE %.4f\n",
            g$mean_gain - crit * se, g$mean_gain + crit * se, 8 / pool$statistic))
cat(sprintf("sd programme (n-1) %.4f\n", sd(prog)))
