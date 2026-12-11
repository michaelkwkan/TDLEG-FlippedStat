# Welch difference of means: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/tutorial_scores_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(tapply(d$score, d$tutorial_group,
             function(x) c(n = length(x), mean = mean(x),
                           sd = sd(x))))
a <- d$score[d$tutorial_group == "A"]
b <- d$score[d$tutorial_group == "B"]
# R default is Welch (var.equal = FALSE); state it anyway.
welch <- t.test(a, b, var.equal = FALSE)
pooled <- t.test(a, b, var.equal = TRUE)  # comparison only
show <- function(name, fit) cat(
  name, "diff =", round(mean(a) - mean(b), 4),
  " t =", round(unname(fit$statistic), 4),
  " df =", round(unname(fit$parameter), 2),
  " p =", round(fit$p.value, 4),
  " 95% CI = (", round(fit$conf.int[1], 4), ",",
  round(fit$conf.int[2], 4), ")\n", sep = "")
show("Welch (var.equal=FALSE): ", welch)
show("Pooled (var.equal=TRUE): ", pooled)
cat("SE Welch =", round(sqrt(var(a)/30 + var(b)/24), 4),
    " marks; subtraction order A - B\n")
