# AI-generated code, checked by running (R 4.3.3, base R). Topic folder.
d <- read.csv("data/shuttle_late_synthetic.csv")
cat("rows:", nrow(d), " missing (-999):", sum(d$wait_min == -999), "\n")
ok <- d[d$wait_min != -999, ]          # -999 is a code, not a wait
tr <- ok[ok$split == "train", ]; te <- ok[ok$split == "test", ]
cat("analysed:", nrow(ok), " train:", nrow(tr), " test:", nrow(te), "\n")
cat("test prevalence late:", sprintf("%.4f", mean(te$late)), "\n")
cat("majority baseline test acc:",
    sprintf("%.4f", max(mean(te$late), 1 - mean(te$late))), "\n")
# Standardise with TRAIN mean/sd only (leakage-safe). R sd() uses n-1.
vars <- c("distance_km", "wait_min")
mu <- colMeans(tr[vars]); sdv <- apply(tr[vars], 2, sd)
cat("train sd distance (n-1):", sprintf("%.4f", sdv[1]), "\n")
ztr <- scale(tr[vars], center = mu, scale = sdv)
zte <- scale(te[vars], center = mu, scale = sdv)
knn_acc <- function(znew, ynew, k) {
  pred <- integer(nrow(znew))
  for (i in seq_len(nrow(znew))) {
    d2 <- colSums((t(ztr) - znew[i, ])^2)   # squared distances to train
    nn <- order(d2, method = "radix")[seq_len(k)]  # stable: ties by row
    pred[i] <- as.integer(mean(tr$late[nn]) > 0.5) # k odd: no vote tie
  }
  mean(pred == ynew)
}
for (k in c(1, 25))
  cat(sprintf("k=%d train acc: %.4f test acc: %.4f\n", k,
              knn_acc(ztr, tr$late, k), knn_acc(zte, te$late, k)))
