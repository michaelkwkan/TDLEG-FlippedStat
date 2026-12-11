# AI-generated code, checked by running. Topic 6.4 continuous models.
# Run from this topic folder: Rscript code/continuous_models.R
cat(R.version.string, "\n")
d <- read.csv("data/wait_models_synthetic.csv")  # synthetic inputs
cat("rows in file:", nrow(d), "\n")
cat("missing (-99) per column:\n"); print(colSums(d == -99))
# Exact uniform W ~ Uniform(0,6): d = density, p = CDF, q = quantile
cat(sprintf("dunif(3,0,6) per min: %.4f\n", dunif(3, 0, 6)))
cat(sprintf("P(1<W<2.5): %.4f\n", punif(2.5, 0, 6) - punif(1, 0, 6)))
cat(sprintf("P(W<=5): %.4f  median W: %.4f\n", punif(5, 0, 6), qunif(0.5, 0, 6)))
# Exact exponential T: rate = 0.30 per min, mean = 1/rate = 3.3333 min
cat(sprintf("dexp(2, rate=0.30) per min: %.4f\n", dexp(2, rate = 0.30)))
cat(sprintf("P(T<=2): %.4f\n", pexp(2, rate = 0.30)))
cat(sprintf("P(T>6): %.4f\n", pexp(6, rate = 0.30, lower.tail = FALSE)))
cat(sprintf("median T qexp(0.5): %.4f  mean = SD: %.4f\n",
            qexp(0.5, rate = 0.30), 1 / 0.30))
cat(sprintf("P(T>8|T>5): %.4f  P(T>3): %.4f\n",
            pexp(8, rate = 0.30, lower.tail = FALSE) /
              pexp(5, rate = 0.30, lower.tail = FALSE),
            pexp(3, rate = 0.30, lower.tail = FALSE)))
# Simulation check: seed fixed because randomness is used
set.seed(6404); B <- 200000
w <- runif(B, 0, 6); t <- rexp(B, rate = 0.30)
cat(sprintf("sim P(1<W<2.5): %.4f  sim mean W: %.4f\n",
            mean(w > 1 & w < 2.5), mean(w)))
cat(sprintf("sim P(T>6): %.4f  sim mean T: %.4f  sim median T: %.4f\n",
            mean(t > 6), mean(t), median(t)))
p <- exp(-0.30 * 6)
cat(sprintf("Monte Carlo SE for tail: %.5f\n", sqrt(p * (1 - p) / B)))
