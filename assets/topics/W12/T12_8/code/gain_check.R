# AI-generated code, checked by running (R 4.3.3, base R).
# Run from the topic folder. No randomness, so no seed is needed.
d <- read.csv("data/postcheck_gains_synthetic.csv")
cat("starters:", nrow(d), "\n")
g <- d$gain_points[d$gain_points != -999]  # -999 = missing
cat("completers:", length(g),
    " missing:", sum(d$gain_points == -999), "\n")
cat("attrition %:", round(100 * mean(d$gain_points == -999), 1), "\n")
cat("mean gain:", sprintf("%.4f", mean(g)), "\n")
cat("sd gain (n-1):", sprintf("%.4f", sd(g)), "\n")  # sd divides by n-1
cat("quartiles (type 7):",
    sprintf("%.4f", quantile(g, c(.25, .5, .75))), "\n")
tt <- t.test(g)  # one-sample t interval for mean gain, df = 37
cat("95% t CI:", sprintf("%.4f", tt$conf.int), "\n")
