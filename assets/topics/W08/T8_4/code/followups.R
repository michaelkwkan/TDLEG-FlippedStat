# Follow-ups: AI-generated code, checked by running (base R).
grp <- read.csv("data/two_groups_synthetic.csv")
a <- grp$score_marks[grp$group == "A"]; b <- grp$score_marks[grp$group == "B"]
cat("Follow-up 1 pooled (var.equal=TRUE) p =",
    round(t.test(a, b, var.equal = TRUE)$p.value, 4),
    " vs Welch p =", round(t.test(a, b)$p.value, 4), "\n")
cat("Follow-up 2 one-sided Welch (alternative='greater') p =",
    round(t.test(a, b, alternative = "greater")$p.value, 4),
    " (half the two-sided p; only if pre-specified)\n")
cls <- read.csv("data/class_scores_synthetic.csv")
cat("Follow-up 3 99% CI one-sample:",
    round(t.test(cls$score_marks, mu = 65, conf.level = 0.99)$conf.int, 4),
    "vs 95% CI:",
    round(t.test(cls$score_marks, mu = 65)$conf.int, 4), "\n")
