# Shuffle simulation, Topic 6.6 (synthetic teaching data)
d <- read.csv("data/T6_6_hk_shuffle_synthetic.csv")
cat(R.version.string, "\n")
cat(sprintf("rows=%d cols=%d missing=%d shortlisted=%d\n",
            nrow(d), ncol(d), sum(is.na(d)), sum(d$shortlisted)))
set.seed(6606)            # seed fixed in advance
B <- 10000                # replications, fixed in advance
y <- d$shortlisted
# sample(y) permutes: default replace = FALSE, size = length(y)
x <- replicate(B, sum(sample(y)[1:24]))
hits <- sum(x >= 21)      # estimator: proportion of hits
phat <- hits / B
se <- sqrt(phat * (1 - phat) / B)   # Monte Carlo SE
cat(sprintf("seed=6606 B=%d hits=%d\n", B, hits))
cat(sprintf("phat=%.4f SE=%.5f 95%% interval=(%.4f, %.4f)\n",
            phat, se, phat - 1.96 * se, phat + 1.96 * se))
