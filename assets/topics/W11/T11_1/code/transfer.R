# Transfer rents: AI-generated code, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/rent_transfer_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("district levels (first = reference):",
    paste(levels(factor(d$district)), collapse = " | "), "\n")
crude <- lm(rent_hkd ~ area_sqft, data = d)
adj <- lm(rent_hkd ~ area_sqft + district, data = d)
cat("crude area slope:", round(coef(crude)["area_sqft"], 4),
    " R-squared:", round(summary(crude)$r.squared, 4), "\n")
print(round(coef(summary(adj))[, 1:2], 4))
cat("adjusted R-squared:", round(summary(adj)$r.squared, 4),
    " n =", nobs(adj), "\n")
