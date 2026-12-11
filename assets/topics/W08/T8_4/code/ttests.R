# t-tests: AI-generated code, checked by running (base R).
cat("R version:", R.version.string, "\n")
cls <- read.csv("data/class_scores_synthetic.csv")
grp <- read.csv("data/two_groups_synthetic.csv")
pair <- read.csv("data/paired_scores_synthetic.csv")
cat("rows/missing: class", nrow(cls), sum(is.na(cls)),
    " groups", nrow(grp), sum(is.na(grp)),
    " paired", nrow(pair), sum(is.na(pair)), "\n")
show <- function(name, fit, est) cat(name, "est =", round(est, 4),
  " t =", round(unname(fit$statistic), 4),
  " df =", round(unname(fit$parameter), 2),
  " p =", round(fit$p.value, 4),
  " 95% CI = (", round(fit$conf.int[1], 4), ",",
  round(fit$conf.int[2], 4), ")\n", sep = "")
one <- t.test(cls$score_marks, mu = 65)  # one-sample t, df = n - 1
show("One-sample t (mu=65): ", one, mean(cls$score_marks))
a <- grp$score_marks[grp$group == "A"]; b <- grp$score_marks[grp$group == "B"]
cat("group A n/mean/sd:", length(a), mean(a), sd(a),
    " B:", length(b), mean(b), sd(b), "\n")
# R default is Welch (var.equal = FALSE, Welch-Satterthwaite df); state it.
show("Welch t (var.equal=FALSE): ",
     t.test(a, b, var.equal = FALSE), mean(a) - mean(b))
show("Pooled t (var.equal=TRUE, comparison only): ",
     t.test(a, b, var.equal = TRUE), mean(a) - mean(b))
cat("paired gain n/mean/sd:", nrow(pair), mean(pair$gain_marks),
    sd(pair$gain_marks), " corr(pre,post) =",
    round(cor(pair$pre_marks, pair$post_marks), 4), "\n")
show("Paired t (paired=TRUE): ",
     t.test(pair$post_marks, pair$pre_marks, paired = TRUE),
     mean(pair$gain_marks))
show("WRONG independent t on paired data: ",
     t.test(pair$post_marks, pair$pre_marks, paired = FALSE),
     mean(pair$gain_marks))
