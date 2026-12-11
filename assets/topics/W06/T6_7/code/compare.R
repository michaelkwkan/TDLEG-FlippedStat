# AI-generated code, checked by running. Topic 6.7.2: exact comparison.
# No randomness here, so no seed is needed; inputs are the logged run.
par <- read.csv("data/lab_parameters_synthetic.csv")
summ <- read.csv("data/simulated_summary_synthetic.csv")
cat("parameter rows:", nrow(par), "missing:", sum(is.na(par)), "\n")
cat("summary rows:", nrow(summ), "missing:", sum(is.na(summ)), "\n")
n <- par$n_items; p <- par$p_event; k <- par$threshold
B <- summ$replications_B; hits <- summ$hits
phat <- hits / B; se <- sqrt(phat * (1 - phat) / B)
exact <- pbinom(k - 1, n, p, lower.tail = FALSE)  # P(X >= k)
pois <- ppois(k - 1, n * p, lower.tail = FALSE)   # Poisson(lambda = np)
cat(R.version.string, "\n")
cat(sprintf("exact P(X>=%d) = %.5f | Poisson approx = %.5f | approx error = %.6f\n",
            k, exact, pois, pois - exact))
cat(sprintf("phat = %.5f | MC_SE = %.5f | discrepancy = %+.2f SE units\n",
            phat, se, (phat - exact) / se))
for (rel in c(0.05, 0.02))
  cat(sprintf("B for %.0f%% relative SE = %d\n", 100 * rel,
              ceiling((1 - exact) / (exact * rel^2))))
