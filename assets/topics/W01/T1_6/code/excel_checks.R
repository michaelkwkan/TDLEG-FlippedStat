# AI-generated code, checked by running. Topic 1.6 Excel checks in R.
# Run from this topic folder: Rscript code/excel_checks.R
cat(R.version.string, "\n")
# Read as text first, so blank, text and numeric cells stay distinct.
raw <- read.csv("data/w01_quiz_synthetic.csv",
                colClasses = "character", na.strings = character())
cells <- raw$quiz_score                 # blank = missing; no -99 code
x <- suppressWarnings(as.numeric(cells))  # text becomes NA here
x <- x[!is.na(x)]                       # the 18 observed scores
cat("rows in file:", nrow(raw), "\n")               # print n first
cat("COUNT (numeric scores):", length(x), "\n")
cat("COUNTA (non-empty cells):", sum(cells != ""), "\n")
cat("COUNTBLANK (blank cells):", sum(cells == ""), "\n")
cat(sprintf("SUM %.0f  AVERAGE %.4f  MEDIAN %.1f\n",
            sum(x), mean(x), median(x)))
cat(sprintf("MIN %.0f  MAX %.0f\n", min(x), max(x)))
cat(sprintf("STDEV.S (sd, divisor n-1) %.4f\n", sd(x)))
cat(sprintf("STDEV.P (divisor n) %.4f\n",
            sqrt(mean((x - mean(x))^2))))
band <- floor(x / 10) * 10              # pivot-table score bands
for (b in sort(unique(band))) {
  v <- x[band == b]
  cat(sprintf("band [%d,%d): n=%d mean=%.4f\n", b, b + 10,
              length(v), mean(v)))
}
cat(sprintf("weighted grand mean %.4f\n", mean(x)))
cat(sprintf("unweighted band-mean average %.4f\n",
            mean(tapply(x, band, mean))))
first5 <- as.numeric(cells[1:5])        # hand-check subset, rows 1-5
cat(sprintf("first five: mean %.1f median %.1f STDEV.S %.4f\n",
            mean(first5), median(first5), sd(first5)))
cat(sprintf("quartiles (type 7): Q1 %.2f median %.1f Q3 %.2f\n",
            quantile(x, 0.25), median(x), quantile(x, 0.75)))
