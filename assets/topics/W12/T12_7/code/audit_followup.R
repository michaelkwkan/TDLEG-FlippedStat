# Follow-up 1: PPV at several prevalences, Se = Sp = 0.90.
# Base R; run from the topic folder. No randomness.
se <- 0.90; sp <- 0.90
for (pi in c(0.05, 0.10, 0.25, 0.50)) {
  ppv <- se * pi / (se * pi + (1 - sp) * (1 - pi))
  cat(sprintf("prevalence %.2f  PPV %.4f\n", pi, ppv))
}
