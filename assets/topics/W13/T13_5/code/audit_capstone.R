# AI-generated code, checked by running
# (R 4.3.3, base R only). Run from topic folder:
# Rscript code/audit_capstone.R
d <- read.csv("data/capstone_audit_raw_synthetic.csv",
              stringsAsFactors = FALSE)
att <- read.csv("data/attendance_synthetic.csv",
                stringsAsFactors = FALSE)
cat("rows_raw:", nrow(d), "\n")
cat("duplicate_rows:", sum(duplicated(d$id)), "\n")
d <- d[!duplicated(d$id), ]  # keep first copy
cat("students_after_dedup:", nrow(d), "\n")
miss_out <- is.na(d$outcome)
miss_hrs <- is.na(d$hours)
cat("missing_outcome:", sum(miss_out), "\n")
cat("missing_hours:", sum(miss_hrs), "\n")
cat("missing_both:", sum(miss_out & miss_hrs), "\n")
complete <- sum(!miss_out & !miss_hrs)
cat(sprintf("complete_cases: %d (%.1f%%)\n",
            complete, 100 * complete / nrow(d)))
for (g in c("A", "B")) {
  sel <- d$group == g
  cat(sprintf("outcome_missing_group_%s: %d/%d = %.1f%%\n",
              g, sum(miss_out[sel]), sum(sel),
              100 * mean(miss_out[sel])))
}
fault_sci <- d$faculty_code == "SCI"
fault_sleep <- d$sleep_hours == -99
fault_age <- d$age < 10 | d$age > 100
cat(sprintf(paste0("coding_faults: SCI=%d ",
                   "sleep_-99=%d age_flag=%d ",
                   "affected_rows=%d\n"),
            sum(fault_sci), sum(fault_sleep),
            sum(fault_age),
            sum(fault_sci | fault_sleep | fault_age)))
cat(sprintf("prior_mean_outcome_observed: %.1f (n=%d)\n",
            mean(d$prior_score[!miss_out]),
            sum(!miss_out)))
cat(sprintf("prior_mean_outcome_missing: %.1f (n=%d)\n",
            mean(d$prior_score[miss_out]),
            sum(miss_out)))
m <- merge(d, att, by = "id", all.x = TRUE)
cat(sprintf(paste0("join: kept=%d matched=%d ",
                   "capstone_only=%d second_only=%d\n"),
            nrow(m), sum(d$id %in% att$id),
            sum(!(d$id %in% att$id)),
            sum(!(att$id %in% d$id))))
# NA below: mean() default is na.rm = FALSE
cat("mean_outcome_default_R:", mean(d$outcome), "\n")
cat(sprintf("sd_prior_R_n_minus_1: %.4f\n",
            sd(d$prior_score)))
