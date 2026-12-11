# AI-generated code, checked by running.
# Run from topics/W04/T4_1: Rscript code/small_multiples.R
cat(R.version.string, "\n")
d <- read.csv("data/tutorial_groups_synthetic.csv")
cat("rows:", nrow(d), "missing score:",
    sum(is.na(d$score)), "\n")
breaks <- seq(40, 90, by = 10)  # common bins
for (g in c("A", "B", "C")) {
  x <- d$score[d$group == g]
  # right = FALSE gives [40,50), [50,60), ... bins.
  h <- hist(x, breaks = breaks, right = FALSE,
            include.lowest = TRUE, plot = FALSE)
  cat(g, "n:", length(x), "counts [40,50)...:",
      h$counts, "sum:", sum(h$counts), "\n")
}
# Default warning: hist() alone uses right = TRUE.
x <- d$score[d$group == "B"]
cat("B default right=TRUE counts:",
    hist(x, breaks = breaks, plot = FALSE)$counts, "\n")
