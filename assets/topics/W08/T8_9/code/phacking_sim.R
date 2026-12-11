# AI-generated code, checked by running. Topic 8.9.1.
cat(R.version.string, "\n")
d <- read.csv("data/outcomes20_synthetic.csv")
cat("rows:", nrow(d), " missing p-values:",
    sum(is.na(d$p_value)), "\n")
cat("smallest p:", min(d$p_value),
    " count p < 0.05:", sum(d$p_value < 0.05), "\n")
cat("Bonferroni adjusted smallest p:",
    min(p.adjust(d$p_value, method = "bonferroni")), "\n")
cat("Holm adjusted smallest p:",
    min(p.adjust(d$p_value, method = "holm")), "\n")
cat("Note: p.adjust default method is holm; named above.\n")
set.seed(20261210)
B <- 10000; k <- 20
mins <- replicate(B, min(runif(k)))
cat("simulation B:", B, " k:", k, " seed: 20261210\n")
cat("P(min p < 0.05) simulated:", mean(mins < 0.05), "\n")
cat("mean smallest p simulated:", mean(mins), "\n")
cat("exact P(min p < 0.05):", 1 - 0.95^k, "\n")
cat("exact mean smallest p:", 1 / (k + 1), "\n")
