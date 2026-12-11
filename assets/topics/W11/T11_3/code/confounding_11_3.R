# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic teaching data only. No randomness, so no seed is needed.
cat(R.version.string, "\n")
d <- read.csv("data/effort_prior_synthetic.csv")
cat(sprintf("effort file rows: %d missing: %d\n", nrow(d), sum(is.na(d))))
short <- lm(score ~ effort, data = d)        # intercept by default
long  <- lm(score ~ effort + prior, data = d)
delta <- lm(prior ~ effort, data = d)
cat(sprintf("short effort slope: %.4f\n", coef(short)[2]))
cat(sprintf("long effort slope: %.4f prior slope: %.4f\n",
            coef(long)[2], coef(long)[3]))
cat(sprintf("delta (prior on effort): %.4f\n", coef(delta)[2]))
rhs <- coef(long)[2] + coef(long)[3] * coef(delta)[2]
cat(sprintf("identity: short %.4f vs long+prior*delta %.4f diff %.2e\n",
            coef(short)[2], rhs, coef(short)[2] - rhs))
quad <- lm(score ~ effort + prior + I(prior^2), data = d)
cat(sprintf("added prior-squared coef: %.4f (form check)\n", coef(quad)[4]))
h <- read.csv("data/hospital_recovery_synthetic.csv")
cat(sprintf("hospital rows: %d missing: %d\n", nrow(h), sum(is.na(h))))
print(table(h$treatment, h$severity))        # overlap cells
rates <- tapply(h$recovered, list(h$treatment, h$severity), mean)
print(round(rates, 4))
pool <- tapply(h$recovered, h$treatment, mean)
cat(sprintf("pooled A %.4f B %.4f diff B-A %.4f\n",
            pool[1], pool[2], pool[2] - pool[1]))
cat(sprintf("standardised 50/50 A %.4f B %.4f\n",
            mean(rates["A", ]), mean(rates["B", ])))
cat(sprintf("standardised combined mix A %.4f B %.4f\n",
            sum(rates["A", ] * c(250, 200) / 450),
            sum(rates["B", ] * c(250, 200) / 450)))
adj <- lm(recovered ~ treatment + severity, data = h)
cat(sprintf("adjusted B-A %.4f severe coef %.4f (ref A, mild)\n",
            coef(adj)[2], coef(adj)[3]))
cat(sprintf("smallest overlap cell: %d\n",
            min(table(h$treatment, h$severity))))
