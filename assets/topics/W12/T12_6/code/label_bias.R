# Label bias audit: true, labelled and detection rates (base R)
df <- read.csv("data/district_labels_synthetic.csv")
cat("rows:", nrow(df), " missing per column:\n"); print(colSums(is.na(df)))
for (g in c("A", "B")) {
  d <- df[df$district == g, ]
  det <- mean(d$labelled_y[d$true_y == 1]); fal <- mean(d$labelled_y[d$true_y == 0])
  cat(sprintf("district %s n=%d true=%.3f labelled=%.3f detection=%.2f false=%.3f\n",
              g, nrow(d), mean(d$true_y), mean(d$labelled_y), det, fal))
}
rates <- tapply(df$labelled_y, df$district, mean)
cat(sprintf("labelled-rate ratio A/B: %.4f\n", rates[["A"]] / rates[["B"]]))
