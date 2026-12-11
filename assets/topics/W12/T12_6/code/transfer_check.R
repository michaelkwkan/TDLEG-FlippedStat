# Transfer audit: clinic survey file share vs reweighted share (base R)
df <- read.csv("data/clinic_file_synthetic.csv")
cat("rows:", nrow(df), " missing per column:\n")
print(colSums(is.na(df)))
cat("dissatisfied in file:", sum(df$dissatisfied), "\n")
cat(sprintf("file share dissatisfied: %.4f\n", mean(df$dissatisfied)))
cat(sprintf("inverse-probability weighted share: %.4f\n",
            weighted.mean(df$dissatisfied, df$weight)))
cat(sprintf("sum of weights: %.0f\n", sum(df$weight)))
