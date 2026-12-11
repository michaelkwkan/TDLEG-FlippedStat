# AI-generated code, checked by running. Topic 5.8 Bayes (Hong Kong trips).
# Run from this topic folder: Rscript code/bayes_hk.R
cat(R.version.string, "\n")
d <- read.csv("data/hk_trips_synthetic.csv")   # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
cat("missing values:", sum(is.na(d)), "\n")
cat("modes in order:", paste(d$mode, collapse = " | "), "\n")
cat("prior sum:", sprintf("%.3f", sum(d$prior)), "\n")
joint <- d$prior * d$p_late_given_mode        # P(mode and late)
cat("joint P(mode and late):", sprintf("%.3f", joint), "\n")
total <- sum(joint)                            # P(late), total probability
posterior <- joint / total                     # P(mode | late), Bayes
cat("P(late):", sprintf("%.3f", total), "\n")
cat("posterior P(mode | late):", sprintf("%.3f", posterior), "\n")
cat("posterior sum:", sprintf("%.3f", sum(posterior)), "\n")
trips <- 1000 * d$prior                        # natural frequencies
late <- trips * d$p_late_given_mode
cat("trips per 1000:", sprintf("%.0f", trips), "\n")
cat("late per 1000:", sprintf("%.0f", late), "\n")
cat("posterior from counts:", sprintf("%.3f", late / sum(late)), "\n")
