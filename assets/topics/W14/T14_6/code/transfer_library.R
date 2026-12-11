
# AI-generated code, checked by running (R 4.3.3, base R). Run from topic folder.
d <- read.csv("data/transfer_library_synthetic.csv")
cat("invited:", nrow(d), "\n")
x <- d$item_workshop[d$item_workshop != -9]  # -9 = did not respond
cat("respondents:", length(x), " missing:", sum(d$item_workshop == -9), "\n")
cat("response rate %:", round(100 * length(x) / nrow(d), 1), "\n")
f <- factor(x, levels = 1:5, ordered = TRUE)
cat("counts 1..5:", as.integer(table(f)), "\n")
cat("agree or strongly agree:", sum(x >= 4), "of", length(x), "\n")
cat("mean (index only):", sprintf("%.4f", mean(x)), "\n")
cat("sd (n-1):", sprintf("%.4f", sd(x)), "\n")
cat("quartiles (type 7):", sprintf("%.4f", quantile(x, c(.25, .5, .75))), "\n")
cat("median category:", median(x), "\n")
