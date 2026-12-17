# E4.7-a — executed by Muse (R 4.3.3, local extraction) — generate engagement.csv (seed 4701) and describe it
set.seed(4701)
n_eng <- 400
lev <- rnorm(n_eng); sty <- rnorm(n_eng)                              # continuous level and style; no groups
minutes_week  <- round(exp(log(120) + 0.5 * lev + 0.2 * rnorm(n_eng)))
forum_posts   <- rpois(n_eng, exp(log(2) + 0.5 * lev + 0.4 * sty))
quiz_attempts <- rpois(n_eng, exp(log(3) + 0.4 * lev - 0.3 * sty))
video_pct     <- round(100 * plogis(0.3 + 0.8 * lev + 0.3 * rnorm(n_eng)), 1)
eng <- data.frame(student_id = sprintf("E%03d", 1:n_eng), minutes_week, forum_posts, quiz_attempts, video_pct)
write.csv(eng, "engagement.csv", row.names = FALSE)
vars <- c("minutes_week", "forum_posts", "quiz_attempts", "video_pct")
E  <- as.matrix(eng[, vars])
Ez <- scale(E)
c(n = nrow(eng), complete_rows = sum(complete.cases(eng)))
round(t(apply(E, 2, function(v) c(mean = mean(v), sd = sd(v), min = min(v), max = max(v)))), 1)
round(cor(E), 2)
x4 <- c(-1.5, -1.0, 0.5, 2.0)                                        # the hand example above
km_hand <- kmeans(x4, centers = c(-1.5, -1.0), algorithm = "Lloyd")
c(km_hand$centers, wss = km_hand$tot.withinss)
