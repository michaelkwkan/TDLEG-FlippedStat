# AI-generated code, checked by running. Topic 2.5 bias in a synthetic survey.
# Run from this topic folder: Rscript code/bias_survey.R
cat(R.version.string, "\n")
d <- read.csv("data/survey_frame_synthetic.csv")   # synthetic teaching data
cat("rows in file (invited):", nrow(d), "\n")
cat("missing support (-99):", sum(d$support == -99), "\n")  # non-respondents
r <- d[d$responded == 1, ]                          # respondents only
cat("respondents:", nrow(r), "\n")
# Response rates and composition: frame versus respondents
for (g in c("hall", "commuter")) {
  sub <- d[d$residence == g, ]
  cat(sprintf("response rate %-8s %d/%d = %.3f\n", g,
      sum(sub$responded), nrow(sub), mean(sub$responded)))
}
cat(sprintf("hall share of frame: %.3f\n", mean(d$residence == "hall")))
cat(sprintf("hall share of respondents: %.3f\n", mean(r$residence == "hall")))
# Support is wording-specific: frame-weight within each arm, never pooled
cat(sprintf("support, respondents pooled (descriptive): %d/%d = %.3f\n",
    sum(r$support), nrow(r), mean(r$support)))
for (w in c("A", "B")) {  # post-stratify by residence within wording arm
  ph <- mean(r$support[r$residence == "hall" & r$wording == w])
  pc <- mean(r$support[r$residence == "commuter" & r$wording == w])
  cat(sprintf("wording %s hall %.3f commuter %.3f frame-weighted %.3f\n",
      w, ph, pc, 0.4 * ph + 0.6 * pc)) }  # A: 0.680, B: 0.480
# Wording experiment among respondents; check response by wording first
for (w in c("A", "B"))
  cat(sprintf("response rate wording %s: %.3f\n", w,
      mean(d$responded[d$wording == w])))
pa <- mean(r$support[r$wording == "A"]); pb <- mean(r$support[r$wording == "B"])
na <- sum(r$wording == "A");             nb <- sum(r$wording == "B")
cat(sprintf("support wording A %d/%d = %.3f  B %d/%d = %.3f\n",
    sum(r$support[r$wording == "A"]), na, pa,
    sum(r$support[r$wording == "B"]), nb, pb))
se <- sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)  # unpooled Wald SE
cat(sprintf("difference A-B: %.3f  unpooled Wald SE: %.4f\n", pa - pb, se))
cat(sprintf("95%% unpooled Wald CI: (%.3f, %.3f)\n",
    (pa - pb) - 1.96 * se, (pa - pb) + 1.96 * se))
# Assumption check: every wording-by-support cell count (normal approx.)
print(table(r$wording, r$support))
cat("min cell count:", min(table(r$wording, r$support)), "\n")
