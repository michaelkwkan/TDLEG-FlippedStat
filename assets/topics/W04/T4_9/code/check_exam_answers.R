# AI-generated code, checked by running (R 4.3.3). Base R only.
# Recompute Items 3, 4, 5, 8 and the post-check gain from the shipped files.
cat(R.version.string, "\n")
counts <- read.csv("data/item3_counts.csv")
vals   <- read.csv("data/item4_values.csv")$x
groups <- read.csv("data/groups_synthetic.csv")
income <- read.csv("data/income_synthetic.csv")$monthly_income_hkd_thousand
gains  <- read.csv("data/postcheck_gains_synthetic.csv")
cat("rows: counts", nrow(counts), "values", length(vals),
    "groups", nrow(groups), "income", length(income),
    "gains", nrow(gains), "\n")
cat("missing gains (non-completers):", sum(is.na(gains$gain_points)), "\n")
p <- counts$joint / counts$total            # condition within each group
cat(sprintf("Item 3 proportions renter/mortgage: %.4f %.4f\n", p[1], p[2]))
cat(sprintf("Item 3 difference (percentage points): %.2f\n", 100 * (p[2] - p[1])))
cat(sprintf("Item 4 mean %.2f  sample SD (n-1) %.4f\n", mean(vals), sd(vals)))
q <- quantile(vals, c(0.25, 0.75), type = 7, names = FALSE)
cat(sprintf("Item 4 quartiles type 7: %.2f %.2f  IQR %.2f\n", q[1], q[2], q[2] - q[1]))
cat(sprintf("Item 5 approx 95%% margin of error: %.4f\n",
            1.96 * sqrt(0.3 * 0.7 / 400)))
cat(sprintf("Item 8 correlation hours/score: %.4f\n",
            cor(groups$study_hours, groups$score)))
cat(sprintf("Item 8 income mean %.2f median %.2f geomean %.2f (HK$ thousand)\n",
            mean(income), median(income), exp(mean(log(income)))))
g <- gains$gain_points[!is.na(gains$gain_points)]   # completers only, stated
se <- sd(g) / sqrt(length(g))
cat(sprintf("gain n %d mean %.2f SD %.2f SE %.4f\n",
            length(g), mean(g), sd(g), se))
cat(sprintf("gain normal-approx interval: %.2f to %.2f points\n",
            mean(g) - 1.96 * se, mean(g) + 1.96 * se))
