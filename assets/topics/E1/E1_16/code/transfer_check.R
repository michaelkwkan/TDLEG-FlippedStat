# AI-generated code, checked by running (R 4.3.3, base R).
# Run from the topic folder. No randomness, so no seed is needed.
d <- read.csv("data/transfer_classrooms_synthetic.csv")
cat("rows", nrow(d), "missing", sum(is.na(d)), "\n")
prog <- d$class_mean[d$arm == "programme"]
ctrl <- d$class_mean[d$arm == "control"]
cat(sprintf("programme mean %.4f control mean %.4f diff %.4f\n",
            mean(prog), mean(ctrl), mean(prog) - mean(ctrl)))
pool <- t.test(prog, ctrl, var.equal = TRUE)
cat(sprintf("pooled t %.4f df %.4f p %.4f\n",
            pool$statistic, pool$parameter, pool$p.value))
welch <- t.test(prog, ctrl)  # R default
cat(sprintf("Welch (R default) t %.4f df %.4f p %.4f\n",
            welch$statistic, welch$parameter, welch$p.value))
vals <- d$class_mean; obs <- abs(mean(prog) - mean(ctrl))
diffs <- combn(6, 3, function(i) abs(mean(vals[i]) - mean(vals[-i])))
cat(sprintf("randomisation p %.4f of %d assignments\n",
            mean(diffs >= obs - 1e-9), length(diffs)))
