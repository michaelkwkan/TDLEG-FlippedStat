# Follow-up: price the two forced parities for Group B.
# Sensitivity held at 80% (TP = 80 of 100 qualified).
cat("Forced selection parity: flagged = 380, FP = 300\n")
cat(sprintf(" FPR = %.4f  precision = %.4f\n", 300/900, 80/380))
cat("Forced predictive parity: precision = 320/380\n")
cat(sprintf(" FP = 15  FPR = %.4f  selection = %.4f\n",
            15/900, 95/1000))
