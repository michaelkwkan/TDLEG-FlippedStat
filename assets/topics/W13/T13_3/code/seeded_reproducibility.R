# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/seeded_reproducibility.R
path <- "data/lab_file_v1_synthetic.csv"
d <- read.csv(path)
cat("file:", path, "rows:", nrow(d), "columns:",
    paste(names(d), collapse = ","), "\n")
cat("missing outcome:", sum(is.na(d$outcome_score)),
    "analysed:", sum(!is.na(d$outcome_score)), "\n")
# Base R ships md5 (tools::md5sum), not sha256: name the algorithm.
cat("md5 first 16:", substr(tools::md5sum(path), 1, 16), "\n")
cat("version:", R.version.string, "\n")
cat("RNGkind:", paste(RNGkind(), collapse = " "), "\n")
app <- na.omit(d$outcome_score[d$group == "app"])
no <- na.omit(d$outcome_score[d$group == "no_app"])
# t.test defaults to Welch (var.equal = FALSE) in R.
w <- t.test(app, no)
cat("Welch diff:", sprintf("%.4f", mean(app) - mean(no)),
    "t:", sprintf("%.4f", unname(w$statistic)),
    "df:", sprintf("%.2f", unname(w$parameter)),
    "p:", sprintf("%.4f", w$p.value), "\n")
estimate <- function(seed, p = 0.51, B = 10000) {
  set.seed(seed); mean(runif(B) < p)
}
e1 <- estimate(112); e2 <- estimate(112); e3 <- estimate(594)
cat("R Mersenne-Twister, p=0.51, B=10000\n")
cat("seed 112 run 1:", sprintf("%.4f", e1),
    "run 2:", sprintf("%.4f", e2), "identical:", e1 == e2, "\n")
cat("seed 594:", sprintf("%.4f", e3), "Monte Carlo SE:",
    sprintf("%.4f", sqrt(e1 * (1 - e1) / 10000)), "\n")
