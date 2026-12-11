# AI-generated code, checked by running. Topic 6.7.1: seeded simulation.
par <- read.csv("data/lab_parameters_synthetic.csv")
cat("rows:", nrow(par), "missing cells:", sum(is.na(par)), "\n")
print(par)
n <- par$n_items; p <- par$p_event
k <- par$threshold; B <- par$replications_B; seed <- par$seed
set.seed(seed)                             # Mersenne-Twister stream
x <- rbinom(B, size = n, prob = p)         # one replication = one batch
hits <- sum(x >= k); phat <- hits / B
se <- sqrt(phat * (1 - phat) / B)
cat(R.version.string, "\n")
cat(sprintf("seed=%d B=%d hits=%d phat=%.5f MC_SE=%.5f\n",
            seed, B, hits, phat, se))
cat(sprintf("mean events per batch = %.5f (model mean = %.5f)\n",
            mean(x), n * p))
cat(sprintf("approx 95%% interval = (%.5f, %.5f)\n",
            phat - 1.96 * se, phat + 1.96 * se))
