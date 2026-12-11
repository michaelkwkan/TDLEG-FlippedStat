# Explore only: counts first, denominators everywhere (base R).
d <- read.csv("data/capstone_exploration_synthetic.csv")
cat("rows", nrow(d), "cols", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cc <- complete.cases(d)
cat("complete cases", sum(cc), "of", nrow(d), "\n")
lo <- d$prior < 55
cat("hours missing, prior<55:", sum(is.na(d$hours[lo])),
    "of", sum(lo), "=", sprintf("%.1f", 100*mean(is.na(d$hours[lo]))), "%\n")
cat("hours missing, prior>=55:", sum(is.na(d$hours[!lo])),
    "of", sum(!lo), "=", sprintf("%.1f", 100*mean(is.na(d$hours[!lo]))), "%\n")
summ <- function(x) c(n = sum(!is.na(x)), mean = mean(x, na.rm = TRUE),
  median = median(x, na.rm = TRUE), sd = sd(x, na.rm = TRUE),
  Q1 = quantile(x, 0.25, na.rm = TRUE, names = FALSE),
  Q3 = quantile(x, 0.75, na.rm = TRUE, names = FALSE))
print(round(rbind(prior = summ(d$prior), hours = summ(d$hours),
                  score = summ(d$score)), 2))
cat("mean score, complete cases:", round(mean(d$score[cc]), 2),
    " observed scores:", round(mean(d$score, na.rm = TRUE), 2), "\n")
h <- hist(d$score, breaks = seq(20, 100, by = 10),
          right = FALSE, plot = FALSE)
cat("score hist counts [20,30)...[90,100):", h$counts, "\n")
q <- quantile(d$score, c(0.25, 0.75), na.rm = TRUE, names = FALSE)
iqr <- q[2] - q[1]; fences <- c(q[1] - 1.5*iqr, q[2] + 1.5*iqr)
cat("score IQR", round(iqr, 2), "fences", round(fences, 2),
    "flagged", sum(d$score < fences[1] | d$score > fences[2],
                    na.rm = TRUE), "of", sum(!is.na(d$score)), "\n")
cat("r(hours,score) cc:", round(cor(d$hours[cc], d$score[cc]), 3),
    " Spearman:", round(cor(d$hours[cc], d$score[cc],
                            method = "spearman"), 3), "\n")
cat("r(prior,score) cc:", round(cor(d$prior[cc], d$score[cc]), 3),
    " r(hours,prior) cc:", round(cor(d$hours[cc], d$prior[cc]), 3), "\n")
for (t in 0:1) {
  v <- d$score[cc & d$tutor == t]
  cat("tutor", t, "n", length(v), "mean", round(mean(v), 2),
      "sd", round(sd(v), 2), "\n")
}
cat("Q1 score, quantile type 7 (default):",
    round(quantile(d$score, 0.25, na.rm = TRUE, names = FALSE), 3),
    " type 1:", round(quantile(d$score, 0.25, na.rm = TRUE,
                               type = 1, names = FALSE), 3), "\n")
