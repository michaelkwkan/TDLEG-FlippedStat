# AI-generated code, checked by running (R 4.3.3, base R only).
sub <- read.csv("data/subgroup_synthetic.csv")
print(sub)
cat(sprintf("Sensitivity gap peak minus off-peak = %.3f\n",
            sub$sensitivity[1] - sub$sensitivity[2]))
cat("Scoped claim: peak sensitivity 0.740 on n = 123 peak departures;\n")
cat("off-peak sensitivity 0.182 on n = 178; no all-day claim.\n")
