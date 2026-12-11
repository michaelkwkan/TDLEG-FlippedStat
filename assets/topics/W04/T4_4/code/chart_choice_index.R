# AI-generated code, checked by running. Topic 4.4 chart choice and index.
# Run from this topic folder: Rscript code/chart_choice_index.R
cat(R.version.string, "\n")
d <- read.csv("data/delay_causes_synthetic.csv")   # synthetic teaching data
cat("delay rows:", nrow(d), " missing counts:", sum(is.na(d$count)), "\n")
cat("total late students:", sum(d$count), "\n")    # n before any share
d$share_pct <- 100 * d$count / sum(d$count)
d <- d[order(d$share_pct), ]                       # ascending for bar plot
print(d, row.names = FALSE)
cat("shares sum (%):", sum(d$share_pct), "\n")     # check: must be 100
cat("top two share (%):", sum(tail(d$share_pct, 2)), "\n")
cat("pie angles (deg):", paste(3.6 * d$share_pct, collapse = ", "), "\n")
cat("largest / overslept ratio:", 42.0 / 21.0, "\n")
f <- read.csv("data/fee_enrolment_synthetic.csv")  # -99 would mean missing
cat("fee rows:", nrow(f), " missing (-99):",
    sum(f$fee_hkd_thousand == -99) + sum(f$enrolment == -99), "\n")
fee_index <- 100 * f$fee_hkd_thousand / f$fee_hkd_thousand[1]  # 2022 = 100
enr_index <- 100 * f$enrolment / f$enrolment[1]
cat("fee index:", paste(fee_index, collapse = ", "), "\n")
cat("enrolment index:", paste(enr_index, collapse = ", "), "\n")
cat("2026 gap (index points):", fee_index[5] - enr_index[5], "\n")
cat("fee rebased to 2024:", paste(round(100 * fee_index / fee_index[3], 1),
    collapse = ", "), "\n")
l <- read.csv("data/library_synthetic.csv")
cat("library rows:", nrow(l), " missing:", sum(is.na(l)), "\n")
cat("visits index:", paste(100 * l$visits_thousand / l$visits_thousand[1],
    collapse = ", "), "\n")
cat("downloads index:",
    paste(100 * l$downloads_thousand / l$downloads_thousand[1],
    collapse = ", "), "\n")
