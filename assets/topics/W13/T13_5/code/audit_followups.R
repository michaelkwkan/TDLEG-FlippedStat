# AI-generated code, checked by running (R 4.3.3, base R only).
d <- read.csv("data/capstone_audit_raw_synthetic.csv",
              stringsAsFactors = FALSE)
att <- read.csv("data/attendance_synthetic.csv",
                stringsAsFactors = FALSE)
d <- d[!duplicated(d$id), ]
# Follow-up 1: affected rows, not the fault sum.
fault <- (d$faculty_code == "SCI") | (d$sleep_hours == -99) |
         (d$age < 10 | d$age > 100)
cat("affected_rows_not_fault_sum:", sum(fault), "not 9+7+2=18\n")
# Follow-up 2: the missing-value default behind the outcome mean.
cat("mean_outcome_na_rm_FALSE:", mean(d$outcome), "\n")
cat(sprintf("mean_outcome_na_rm_TRUE: %.4f over %d observed\n",
            mean(d$outcome, na.rm = TRUE), sum(!is.na(d$outcome))))
# Follow-up 3: left join keeps 240 rows; inner join would keep 235.
cat("left_join_rows:", nrow(merge(d, att, by = "id", all.x = TRUE)),
    " inner_join_rows:", nrow(merge(d, att, by = "id")), "\n")
