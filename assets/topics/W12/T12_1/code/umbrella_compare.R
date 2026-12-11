# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic model probabilities. No randomness, so no seed is needed.
d <- read.csv("data/umbrella_model_synthetic.csv")
cat(sprintf("rows read: %d  prob sum: %.4f\n", nrow(d), sum(d$prob)))
cat(sprintf("missing: %d\n", sum(is.na(d))))
cond <- function(u) {
  sum(d$prob[d$umbrella == u & d$wet == 1]) /
    sum(d$prob[d$umbrella == u])
}
cat(sprintf("P(W=1|U=1) %.4f  P(W=1|U=0) %.4f\n", cond(1), cond(0)))
cat(sprintf("predictive contrast %.4f\n", cond(1) - cond(0)))
cat(sprintf("P(W=1) %.4f = P(W=1|do(U=1)) under the model\n",
            sum(d$prob[d$wet == 1])))
cat("causal contrast under the model: 0.0000\n")
