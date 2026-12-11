# Local reduction + sample check. Full file stays on this machine.
df <- read.csv("data/shuttle_full_synthetic.csv")
cat("rows:", nrow(df), "cols:", ncol(df),
    "missing cells:", sum(is.na(df)), "\n")
agg <- aggregate(crowded ~ hour + rain + teaching_week, data = df,
                 FUN = function(x) c(n = length(x), rate = mean(x)))
agg <- data.frame(agg[1:3], agg$crowded)
cat("agg rows:", nrow(agg), "sum of n:", sum(agg$n), "\n")
cat(sprintf("weighted rate:  %.4f\n", sum(agg$n * agg$rate) / sum(agg$n)))
cat(sprintf("unweighted mean of 56 rates: %.4f\n", mean(agg$rate)))
set.seed(42)
idx <- c(sample(which(df$peak == 0), 1500),
         sample(which(df$peak == 1), 500))
samp <- df[idx, ]
phat <- mean(samp$crowded); p <- mean(df$crowded)
se <- sqrt(p * (1 - p) / 2000)
cat("sample rows:", nrow(samp), "peak rows:", sum(samp$peak),
    "crowded:", sum(samp$crowded), "\n")
cat(sprintf("sample rate: %.4f  full rate: %.4f\n", phat, p))
cat(sprintf("SE at full p: %.4f  z = %.2f\n", se, (phat - p) / se))
half <- 1.96 * sqrt(phat * (1 - phat) / 2000)
cat(sprintf("Wald 95%% CI for sample rate: (%.3f, %.3f)\n",
            phat - half, phat + half))
first <- mean(df$crowded[1:2000])
cat(sprintf("first-2000 rate: %.4f  z = %.1f\n", first, (first - p) / se))
cat(R.version.string, "\n")
