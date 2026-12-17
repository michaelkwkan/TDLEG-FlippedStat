# E3.2-a  Generate the raw files, build the modelling table, print the row ledger
set.seed(3101)
n_class <- 48; per <- 30; N <- n_class * per
ids   <- sprintf("S%04d", 1:N)
cls   <- rep(sprintf("C%02d", 1:n_class), each = per)
fac   <- rep(sample(c("Arts", "Business", "Engineering", "Science", "Social Science"),
                    n_class, replace = TRUE), each = per)                    # faculty is class-level
enrol <- data.frame(student_id = ids, class_id = cls, faculty = fac,
                    year = sample(1:4, N, TRUE, prob = c(.4, .3, .2, .1)),
                    attendance = pmin(100, pmax(10, round(rnorm(N, 75, 15)))),
                    ptjob = rbinom(N, 1, 0.35))
enrol$quiz <- pmin(100, pmax(0, round(rnorm(N, 65, 14) + 0.2 * (enrol$attendance - 75))))
extra <- sprintf("X%03d", 1:12)                       # session-only IDs (auditors): no enrolment record
nsess <- rpois(N + 12, 33)
sessions <- data.frame(student_id = rep(c(ids, extra), nsess),
                       minutes = round(rlnorm(sum(nsess), log(40), 0.6)))
# --- the pipeline, with a ledger after every arrow ---
ledger <- c(raw_sessions = nrow(sessions))
per_student <- aggregate(minutes ~ student_id, data = sessions, FUN = mean)
ledger["one_row_per_student"] <- nrow(per_student)
joined <- merge(per_student, enrol, by = "student_id", all.x = TRUE)
ledger["after_left_join"] <- nrow(joined)
ledger["unmatched_flagged"] <- sum(is.na(joined$class_id))
spine <- joined[!is.na(joined$class_id), ]
ledger["matched_students"] <- nrow(spine)
# --- outcome and the leaky post-outcome column (generating truth) ---
ceff <- rnorm(n_class, 0, 0.4)[match(spine$class_id, sprintf("C%02d", 1:n_class))]
eta  <- -1.75 - 0.06 * (spine$attendance - 75) - 0.05 * (spine$quiz - 65) +
        0.5 * spine$ptjob + 0.005 * (spine$minutes - 40) + ceff
spine$dropout <- rbinom(nrow(spine), 1, plogis(eta))
spine$withdraw_form <- ifelse(spine$dropout == 1, rbinom(nrow(spine), 1, 0.92),
                                                  rbinom(nrow(spine), 1, 0.02))
spine$noise <- rnorm(nrow(spine))                     # a pure-noise column for E3.11
spine$faculty <- factor(spine$faculty)
dev    <- spine[spine$class_id <= "C40", ]
sealed <- spine[spine$class_id >  "C40", ]
ledger["development"] <- nrow(dev); ledger["sealed_test"] <- nrow(sealed)
ledger
c(base_rate_dev = mean(dev$dropout), classes_dev = length(unique(dev$class_id)),
  classes_sealed = length(unique(sealed$class_id)))
write.csv(dev, "dropout_dev.csv", row.names = FALSE)      # sealed set written separately, not opened
write.csv(sealed, "dropout_sealed.csv", row.names = FALSE)