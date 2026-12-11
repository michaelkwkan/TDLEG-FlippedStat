# AI-generated code, checked by running (R 4.3.3, base R only).
d <- read.csv("data/workshop_transfer_synthetic.csv",
              stringsAsFactors = FALSE)
cat("rows_raw:", nrow(d), "\n")
cat("duplicate_rows:", sum(duplicated(d$id)), "\n")
d <- d[!duplicated(d$id), ]
cat("participants_after_dedup:", nrow(d), "\n")
cat("missing_rating:", sum(is.na(d$rating)), "\n")
cat("missing_minutes:", sum(is.na(d$minutes)), "\n")
cat("missing_both:", sum(is.na(d$rating) & is.na(d$minutes)), "\n")
complete <- sum(!is.na(d$rating) & !is.na(d$minutes))
cat(sprintf("complete_cases: %d (%.1f%%)\n",
            complete, 100 * complete / nrow(d)))
cat("mean_rating_default_R:", mean(d$rating), "\n")  # NA: na.rm = FALSE
cat(sprintf("mean_rating_na_rm_TRUE: %.4f over %d observed\n",
            mean(d$rating, na.rm = TRUE), sum(!is.na(d$rating))))
