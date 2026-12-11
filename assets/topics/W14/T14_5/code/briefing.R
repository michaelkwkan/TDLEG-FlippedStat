# Briefing headline check: AI-generated code, checked by running.
cat(R.version.string, "\n")
d <- read.csv("data/capstone_synthetic.csv")
cat("rows:", nrow(d), " missing hours:", sum(is.na(d$hours)),
    " missing prior:", sum(is.na(d$prior)),
    " missing tutor:", sum(is.na(d$tutor)),
    " missing score:", sum(is.na(d$score)), "\n")
cc <- d[complete.cases(d[, c("hours", "prior", "tutor", "score")]), ]
cat("complete cases analysed:", nrow(cc), "of", nrow(d), "\n")
# lm drops incomplete model rows by default (na.action = na.omit).
fit <- lm(score ~ hours + prior + tutor, data = cc)
s <- summary(fit)$coefficients
ci <- confint(fit, "hours", level = 0.95)  # t interval, df = 201
cat(sprintf("adjusted slope hours = %.4f points per hour\n", s["hours", 1]))
cat(sprintf("SE = %.4f  t = %.4f  df = %d  p = %.2g\n",
            s["hours", 2], s["hours", 3], fit$df.residual, s["hours", 4]))
cat(sprintf("95%% CI = (%.4f, %.4f); prior = %.4f; tutor = %.4f\n",
            ci[1], ci[2], s["prior", 1], s["tutor", 1]))
opening <- paste("Should students be required to revise an extra",
  "hour? We looked at records for 240 students in this synthetic",
  "cohort; 205 had complete information. Comparing students with",
  "similar starting scores and the same tutoring status, those who",
  "revised an hour more scored about 1.4 points higher, plausibly",
  "0.9 to 1.9 points. But nobody was assigned revision time, so",
  "this does not show requiring the hour would raise anyone's score.")
words <- length(strsplit(trimws(opening), "\\s+")[[1]])
cat(sprintf("opening words = %d; minutes at 130 wpm = %.2f\n",
            words, words / 130))
for (needle in c("205 had complete information", "0.9 to 1.9",
                 "nobody was assigned revision time"))
  cat("scope string present:", needle, "=",
      grepl(needle, opening, fixed = TRUE), "\n")
