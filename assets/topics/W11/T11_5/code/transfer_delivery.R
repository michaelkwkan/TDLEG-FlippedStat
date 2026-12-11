# Topic 11.5 method transfer: delivery times, same referees.
# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/transfer_delivery.R
d <- read.csv("data/transfer_delivery_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
forms <- list(
  delivery_min ~ distance_km,
  delivery_min ~ distance_km + parcels,
  delivery_min ~ distance_km + parcels + traffic_z,
  delivery_min ~ distance_km + parcels + traffic_z +
    vehicle_age_yr)
fits <- lapply(forms, function(f) lm(f, data = d))  # same rows
cv_rmse <- function(f) {          # 5 folds: row number mod 5
  fold <- (seq_len(nrow(d)) - 1) %% 5; sq <- c()
  for (k in 0:4) {
    m <- lm(f, data = d[fold != k, ])
    sq <- c(sq, (d$delivery_min[fold == k] -
                 predict(m, d[fold == k, ]))^2)
  }
  sqrt(mean(sq))
}
for (i in 1:4) {
  m <- fits[[i]]; s <- summary(m)
  cat(sprintf(paste0("T%d p=%d RSS=%.1f R2=%.3f adjR2=%.3f ",
                     "AIC=%.1f BIC=%.1f cvRMSE=%.3f\n"),
              i, length(coef(m)), sum(resid(m)^2),
              s$r.squared, s$adj.r.squared, AIC(m), BIC(m),
              cv_rmse(forms[[i]])))
}
cat("Nested F tests (pairwise anova):\n")
print(anova(fits[[2]], fits[[3]]))   # add traffic_z
print(anova(fits[[2]], fits[[4]]))   # add both extra terms
