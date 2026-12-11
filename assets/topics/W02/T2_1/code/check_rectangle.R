# AI-generated code, checked by running. Topic 2.1 tidy-rectangle check.
# Run from this topic folder: Rscript code/check_rectangle.R
cat(R.version.string, "\n")
d <- read.csv("data/survey_synthetic.csv", fileEncoding = "UTF-8",
              stringsAsFactors = FALSE)  # text stays character, not factor
cat("dimensions (rows x cols):", nrow(d), "x", ncol(d), "\n")
cat("columns:", paste(names(d), collapse = ", "), "\n")
print(sapply(d, class))        # guessed types: check sleep_hours!
cat("unique id:", length(unique(d$id)),
    " duplicated id:", sum(duplicated(d$id)), "\n")
cat("sleep blank:", sum(d$sleep_hours == ""),
    " unknown:", sum(d$sleep_hours == "unknown"), "\n")
cat("commute -99 code:", sum(d$commute_min == -99), "\n")
sleep <- suppressWarnings(as.numeric(d$sleep_hours))  # blank/unknown -> NA
cat("valid sleep:", sum(!is.na(sleep)),
    " valid commute:", sum(d$commute_min != -99), "\n")
print(table(d$faculty))        # alphabetical; grain: one row per student
cat("grain check: rows == unique id?",
    nrow(d) == length(unique(d$id)), "\n")
