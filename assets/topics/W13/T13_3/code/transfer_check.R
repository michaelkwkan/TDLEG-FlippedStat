# AI-generated code, checked by running (R 4.3.3, base R only).
# Method transfer: new file, new event probability, new seeds.
# Run from the topic folder: Rscript code/transfer_check.R
path <- "data/transfer_club_synthetic.csv"
d <- read.csv(path)
cat("file:", path, "rows:", nrow(d),
    "missing outcome:", sum(is.na(d$outcome_score)),
    "analysed:", sum(!is.na(d$outcome_score)), "\n")
cat("md5 first 16:", substr(tools::md5sum(path), 1, 16),
    "version:", R.version.string, "\n")
club <- na.omit(d$outcome_score[d$group == "club"])
no <- na.omit(d$outcome_score[d$group == "no_club"])
w <- t.test(club, no)  # Welch by default in R
cat("Welch diff:", sprintf("%.4f", mean(club) - mean(no)),
    "t:", sprintf("%.4f", unname(w$statistic)),
    "df:", sprintf("%.2f", unname(w$parameter)),
    "p:", sprintf("%.4f", w$p.value), "\n")
estimate <- function(seed, p = 0.30, B = 5000) {
  set.seed(seed); mean(runif(B) < p)
}
e1 <- estimate(2026); e2 <- estimate(2026); e3 <- estimate(7)
cat("R Mersenne-Twister, p=0.30, B=5000\n")
cat("seed 2026 run 1:", sprintf("%.4f", e1),
    "run 2:", sprintf("%.4f", e2), "identical:", e1 == e2, "\n")
cat("seed 7:", sprintf("%.4f", e3), "Monte Carlo SE:",
    sprintf("%.4f", sqrt(e1 * (1 - e1) / 5000)), "\n")
