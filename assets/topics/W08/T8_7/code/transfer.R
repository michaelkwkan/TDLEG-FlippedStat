# Method transfer (independent binary): AI-generated, checked by running.
cat(R.version.string, "\n")
d <- read.csv("data/tutorial_completion_synthetic.csv")
cat("rows:", nrow(d), "missing cells:", sum(is.na(d)), "\n")
tab <- table(d$format, d$completed)  # rows: In-person, Online
print(tab)
p <- tapply(d$completed, d$format, mean)
cat(sprintf("completion: In-person = %.4f  Online = %.4f  diff = %.4f\n",
            p[["In-person"]], p[["Online"]],
            p[["In-person"]] - p[["Online"]]))
# R applies Yates correction by default in a 2x2 table.
yates <- chisq.test(tab)
cat(sprintf("Chi-square Yates (R default): X2 = %.4f df = %.0f p = %.4f\n",
            yates$statistic, yates$parameter, yates$p.value))
cat("expected counts:", sprintf("%.1f", yates$expected), "\n")
plain <- chisq.test(tab, correct = FALSE)
cat(sprintf("Chi-square no Yates: X2 = %.4f df = %.0f p = %.4f\n",
            plain$statistic, plain$parameter, plain$p.value))
