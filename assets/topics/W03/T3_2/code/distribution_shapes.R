# AI-generated code, checked by running. Topic 3.2 distribution shapes.
# Run from this topic folder: Rscript code/distribution_shapes.R
cat(R.version.string, "\n")
d <- read.csv("data/sleep_synthetic.csv", na.strings = c("", "unknown"))
cat("sleep rows:", nrow(d), " missing:", sum(is.na(d$sleep_hours)), "\n")
x <- d$sleep_hours[!is.na(d$sleep_hours)]   # valid sleep hours only
cat("valid n:", length(x), " mean:", round(mean(x), 2),
    " median:", median(x), "\n")
h1 <- hist(x, breaks = seq(5, 10, by = 1), right = FALSE, plot = FALSE)
cat("width 1.0 counts [5,6)...[9,10):", h1$counts, "\n")
cat("width 1.0 density heights:", round(h1$density, 4), "\n")
h05 <- hist(x, breaks = seq(5, 9.5, by = 0.5), right = FALSE, plot = FALSE)
cat("width 0.5 counts [5,5.5)...[9,9.5):", h05$counts, "\n")
hd <- hist(x, plot = FALSE)  # default: Sturges classes, then pretty breaks
cat("default hist breaks:", hd$breaks, "\n")
cat("default hist counts (right-closed):", hd$counts, "\n")
cat("nclass.FD:", nclass.FD(x), " nclass.Sturges:", nclass.Sturges(x), "\n")
tab <- table(x)
cat("dotplot tallest stack:", max(tab), "at", names(tab)[which.max(tab)], "h\n")
q <- read.csv("data/quiz_synthetic.csv")    # blank quiz_score = missing
qv <- q$quiz_score[!is.na(q$quiz_score)]
cat("quiz rows:", nrow(q), " missing:", sum(is.na(q$quiz_score)),
    " valid n:", length(qv), "\n")
cat("quiz stem-and-leaf (key 5|3 = 53):\n")
for (s in sort(unique(qv %/% 10)))
  cat(s, "|", paste(sort(qv[qv %/% 10 == s] %% 10), collapse = ""), "\n")
skew <- function(v) mean((v - mean(v))^3) / mean((v - mean(v))^2)^1.5
cx <- read.csv("data/counterexample_synthetic.csv")$value
cat("moment skewness sleep/quiz/counterexample:",
    round(c(skew(x), skew(qv), skew(cx)), 2), "\n")
cat("counterexample mean:", mean(cx), " median:", median(cx), "\n")
