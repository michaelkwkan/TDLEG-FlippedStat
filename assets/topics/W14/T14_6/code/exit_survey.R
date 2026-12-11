
# AI-generated code, checked by running (R 4.3.3, base R). Run from topic folder.
d <- read.csv("data/exit_survey_synthetic.csv")
cat("invited:", nrow(d), "\n")
x <- d$item_check_ai[d$item_check_ai != -9]  # -9 = did not respond
cat("respondents:", length(x), " missing:", sum(d$item_check_ai == -9), "\n")
cat("response rate %:", round(100 * length(x) / nrow(d), 1), "\n")
# Ordered factor: levels fixed 1..5, never alphabetical label order.
f <- factor(x, levels = 1:5,
            labels = c("Strongly disagree", "Disagree", "Neutral",
                       "Agree", "Strongly agree"), ordered = TRUE)
cat("counts 1..5:", as.integer(table(f)), "\n")  # table() keeps level order
cat("agree or strongly agree:", sum(x >= 4), "of", length(x), "\n")
cat("mean (index only):", sprintf("%.4f", mean(x)), "\n")
cat("sd (n-1):", sprintf("%.4f", sd(x)), "\n")  # sd() divides by n-1
cat("quartiles (type 7):", sprintf("%.4f", quantile(x, c(.25, .5, .75))), "\n")
cat("median category:", median(x), "\n")
