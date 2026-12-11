# AI-generated code, checked by running. Topic 2.3 types of study.
# Run from this topic folder: Rscript code/design_claims.R
cat(R.version.string, "\n"); set.seed(20261210)
d <- read.csv("data/design_population_synthetic.csv")  # synthetic data
cat("rows:", nrow(d), " missing prior_score:", sum(d$prior_score == -99), "\n")
cat("census observed pass %:", 100 * mean(d$observed_pass), "\n")
s <- d[sample(nrow(d), 50), ]                          # random sample
cat("random sample n=50 pass %:", 100 * mean(s$observed_pass), "\n")
obs <- tapply(d$observed_pass, d$app_selfchosen, mean) # 0 = no app, 1 = app
cat("observational no-app/app %:", 100*obs[1], 100*obs[2],
    " diff pp:", 100 * diff(obs), "\n")
for (p in c("strong", "weak")) {                       # within preparation
  z <- d[d$preparation == p, ]
  m <- tapply(z$observed_pass, z$app_selfchosen, mean)
  cat(p, "observational diff pp:", 100 * diff(m), "\n") }
d$assigned <- sample(rep(0:1, each = 200))             # randomised experiment
d$pass_rct <- ifelse(d$assigned == 1, d$pass_if_app, d$pass_if_no_app)
rct <- tapply(d$pass_rct, d$assigned, mean)
cat("randomised no-app/app %:", 100*rct[1], 100*rct[2],
    " diff pp:", 100 * diff(rct), "\n")
cat("true effect in simulation pp:",
    100 * mean(d$pass_if_app - d$pass_if_no_app), "\n")
cat("strong share, self-chosen app %:",
    100 * mean(d$preparation[d$app_selfchosen == 1] == "strong"),
    " assigned app %:",
    100 * mean(d$preparation[d$assigned == 1] == "strong"), "\n")
