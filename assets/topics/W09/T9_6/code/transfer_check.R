# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/transfer_check.R
d <- read.csv("data/transfer_rainfall_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
cat("rainfall range:", range(d$rainfall_mm), "\n")
fit <- lm(yield_t_ha ~ rainfall_mm, data = d)
cat("intercept:", sprintf("%.4f", coef(fit)[1]),
    " slope:", sprintf("%.5f", coef(fit)[2]), "\n")
cat("Pearson r:", sprintf("%.4f", cor(d$rainfall_mm, d$yield_t_ha)),
    " r^2:", sprintf("%.4f", cor(d$rainfall_mm, d$yield_t_ha)^2), "\n")
cat("predicted yield at 150 mm:",
    sprintf("%.4f", coef(fit)[1] + 150 * coef(fit)[2]), "\n")
