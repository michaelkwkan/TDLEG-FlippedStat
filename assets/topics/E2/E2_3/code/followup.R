# Follow-up: "Now switch Yates off and add a Newcombe interval."
cat(R.version.string, "\n")
tab <- matrix(c(30, 170, 50, 150), 2, byrow = TRUE)
print(chisq.test(tab, correct = FALSE)$p.value)  # Yates OFF
print(chisq.test(tab, correct = TRUE)$p.value)   # Yates ON (default)
# Newcombe interval built from Wilson score intervals by hand:
wilson <- function(p, n, z = 1.959964) {
  den <- 1 + z^2/n; cen <- (p + z^2/(2*n)) / den
  half <- z * sqrt(p*(1-p)/n + z^2/(4*n^2)) / den
  c(cen - half, cen + half) }
w1 <- wilson(0.15, 200); w0 <- wilson(0.25, 200); rd <- -0.10
cat(sprintf("RD 95%% CI (Newcombe): %.3f to %.3f\n",
  rd - sqrt((0.15-w1[1])^2 + (w0[2]-0.25)^2),
  rd + sqrt((w1[2]-0.15)^2 + (0.25-w0[1])^2)))
