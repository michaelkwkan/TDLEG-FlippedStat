# AI-generated code, checked by running (R 4.3.3, base R only).
# The buggy function an AI tool might offer, then the repair.
mean_journey_buggy <- function(x) {
  sum(x, na.rm = TRUE) / length(x)
}
cat("buggy c(30, 40):", mean_journey_buggy(c(30, 40)), "\n")
cat("buggy c(30, 40, NA):",
    mean_journey_buggy(c(30, 40, NA)), "\n")
cat("buggy c(NA, NA):",
    mean_journey_buggy(c(NA_real_, NA_real_)), "\n")
mean_journey <- function(x) {
  vals <- x[!is.na(x)]
  if (length(vals) == 0) return(NA_real_)
  sum(vals) / length(vals)
}
stopifnot(mean_journey(c(30, 40)) == 35)
stopifnot(mean_journey(c(30, 40, NA)) == 35)
stopifnot(is.na(mean_journey(c(NA_real_, NA_real_))))
stopifnot(is.na(mean_journey(numeric(0))))
cat("fixed: all tests passed\n")
cat("fixed c(30, 40, NA):", mean_journey(c(30, 40, NA)), "\n")
