# AI-generated code, checked by running.
# nnet::multinom: the first factor level is the
# baseline; the other rows print alphabetically.
d <- read.csv("data/commute_synthetic.csv")
cat("rows", nrow(d), "missing", sum(is.na(d)), "\n")
print(table(d$rainy, d$mode))
d$mode <- relevel(factor(d$mode), ref = "MTR")
fit <- nnet::multinom(mode ~ rainy, data = d,
                      trace = FALSE)
co <- coef(fit)
for (m in rownames(co)) {
  cat(sprintf("%s vs MTR: rainy coef %.3f  RRR %.3f\n",
              m, co[m, "rainy"],
              exp(co[m, "rainy"])))
}
p <- predict(fit, newdata = data.frame(rainy = c(0, 1)),
             type = "probs")
cat("predicted dry shares MTR bus taxi walk:",
    paste(sprintf("%.3f", p[1, ]), collapse = " "),
    "\n")
cat("predicted rainy shares MTR bus taxi walk:",
    paste(sprintf("%.3f", p[2, ]), collapse = " "),
    "\n")
cat(R.version.string, "| nnet",
    as.character(packageVersion("nnet")), "\n")
