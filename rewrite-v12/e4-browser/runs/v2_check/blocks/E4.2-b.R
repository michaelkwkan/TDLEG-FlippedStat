# E4.2-b — executed by Muse (R 4.3.3, local extraction) — generate wellbeing_items.csv (seed 4201) and print its correlation matrix
set.seed(4201)
n_wb     <- 300
f_study  <- rnorm(n_wb)
f_social <- 0.3 * f_study + sqrt(1 - 0.3^2) * rnorm(n_wb)       # the two influences correlate 0.3
lam      <- c(0.76, 0.74, 0.70, 0.70, 0.68, 0.66)
fac      <- cbind(f_study, f_study, f_study, f_social, f_social, f_social)
cuts_std  <- c(-Inf, -1.3, -0.4, 0.4, 1.3, Inf)
cuts_easy <- c(-Inf, -2.0, -1.2, -0.3, 0.5, Inf)                  # q3 is an 'easy' item: answers bunch at 5
resp <- sapply(1:6, function(j) {
  z <- lam[j] * fac[, j] + sqrt(1 - lam[j]^2) * rnorm(n_wb)
  as.integer(cut(z, if (j == 3) cuts_easy else cuts_std)) })
wb <- data.frame(student_id = sprintf("W%03d", 1:n_wb),
                 q1 = resp[, 1], q2 = resp[, 2], q3 = resp[, 3],
                 q4 = resp[, 4], q5 = resp[, 5], q6_raw = 6L - resp[, 6])   # q6 stored as worded
write.csv(wb, "wellbeing_items.csv", row.names = FALSE)
X  <- cbind(as.matrix(wb[, c("q1", "q2", "q3", "q4", "q5")]), q6 = 6L - wb$q6_raw)   # recode q6
Rw <- cor(X)
c(n = nrow(X), complete_rows = sum(complete.cases(X)))
round(Rw, 2)
mean_offdiag <- function(M) mean(M[upper.tri(M)])
round(c(within_study = mean_offdiag(Rw[1:3, 1:3]), within_social = mean_offdiag(Rw[4:6, 4:6]),
        between = mean(Rw[1:3, 4:6]), rbar_all = mean_offdiag(Rw)), 3)
