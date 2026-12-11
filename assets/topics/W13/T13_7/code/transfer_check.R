# Transfer exploration, same discipline (base R).
d <- read.csv("data/transfer_workshop_synthetic.csv")
cat("rows", nrow(d), "cols", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cc <- complete.cases(d)
cat("complete cases", sum(cc), "of", nrow(d), "\n")
lo <- d$baseline < 52
cat("practice missing, baseline<52:",
    sum(is.na(d$practice[lo])), "of", sum(lo), "=",
    sprintf("%.1f", 100*mean(is.na(d$practice[lo]))), "%\n")
cat("practice missing, baseline>=52:",
    sum(is.na(d$practice[!lo])), "of", sum(!lo), "=",
    sprintf("%.1f", 100*mean(is.na(d$practice[!lo]))), "%\n")
summ <- function(x) c(n = sum(!is.na(x)), mean = mean(x, na.rm = TRUE),
  median = median(x, na.rm = TRUE), sd = sd(x, na.rm = TRUE),
  Q1 = quantile(x, 0.25, na.rm = TRUE, names = FALSE),
  Q3 = quantile(x, 0.75, na.rm = TRUE, names = FALSE))
print(round(rbind(baseline = summ(d$baseline),
                  practice = summ(d$practice),
                  quiz = summ(d$quiz)), 2))
cat("mean quiz, complete cases:", round(mean(d$quiz[cc]), 2),
    " observed:", round(mean(d$quiz, na.rm = TRUE), 2), "\n")
q <- quantile(d$quiz, c(0.25, 0.75), na.rm = TRUE, names = FALSE)
iqr <- q[2] - q[1]; fences <- c(q[1] - 1.5*iqr, q[2] + 1.5*iqr)
cat("quiz fences", round(fences, 2), "flagged",
    sum(d$quiz < fences[1] | d$quiz > fences[2], na.rm = TRUE),
    "of", sum(!is.na(d$quiz)), "\n")
cat("r(practice,quiz) cc:",
    round(cor(d$practice[cc], d$quiz[cc]), 3),
    " r(baseline,quiz) cc:",
    round(cor(d$baseline[cc], d$quiz[cc]), 3), "\n")
for (t in 0:1) {
  v <- d$quiz[cc & d$attended == t]
  cat("attended", t, "n", length(v), "mean", round(mean(v), 2),
      "sd", round(sd(v), 2), "\n")
}
