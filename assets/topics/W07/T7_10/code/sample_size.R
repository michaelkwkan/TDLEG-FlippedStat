# AI-generated code, checked by running. Synthetic planning inputs only.
cat(R.version.string, "\n")
d <- read.csv("data/planning_inputs_synthetic.csv")
cat(sprintf("rows=%d missing_cells=%d\n", nrow(d), sum(is.na(d))))
z <- 1.96  # slide value; qnorm(0.975)=1.959964
n_mean <- function(sigma, E) (z * sigma / E)^2
n_prop <- function(p, E) z^2 * p * (1 - p) / E^2
show <- function(label, raw)
  cat(sprintf("%s raw=%.4f ceil=%d round=%d\n",
              label, raw, ceiling(raw), round(raw)))
show("mean commute sigma=12 E=2", n_mean(12, 2))
show("prop conservative p=0.50 E=0.03", n_prop(0.50, 0.03))
show("prop pilot p=0.30 E=0.03", n_prop(0.30, 0.03))
show("invitations 139/0.70", 139 / 0.70)
show("dropout inflation 139/0.85", 139 / 0.85)
cat(sprintf("margin at n=138: %.4f min (target 2)\n",
            z * 12 / sqrt(138)))
cat(sprintf("margin at n=896, p=0.30: %.4f pp (target 3)\n",
            100 * z * sqrt(0.30 * 0.70 / 896)))
cat(sprintf("margin at n=278 (doubled): %.4f min\n",
            z * 12 / sqrt(278)))
show("halved margin E=1", n_mean(12, 1))
# Small-sample mean: iterate t critical value with df = n - 1.
n <- ceiling(n_mean(4, 2))
repeat {
  raw_t <- (qt(0.975, df = n - 1) * 4 / 2)^2
  if (ceiling(raw_t) == n) break
  n <- ceiling(raw_t)
}
cat(sprintf("small mean sigma=4 E=2: z-plan=%d t-plan=%d raw_t=%.4f\n",
            ceiling(n_mean(4, 2)), n, raw_t))
cat(sprintf("round half-to-even check: round(2.5)=%d round(3.5)=%d\n",
            round(2.5), round(3.5)))
# Different question: power to detect delta=2, not a margin target.
cat(sprintf("power.t.test(delta=2,sd=12,power=0.80) n=%.2f\n",
            power.t.test(delta = 2, sd = 12, sig.level = 0.05,
                         power = 0.80, type = "one.sample")$n))
