# AI-generated code, checked by running. Run from the topic folder.
cat(R.version.string, "\n")
d <- read.csv("data/w01_quiz_synthetic.csv")
print(names(d))                 # check column names first
s <- d$quiz_score
cat("rows read:", nrow(d), " blanks:", sum(is.na(s)),
    " used:", sum(!is.na(s)), "\n")   # counts before any result
cat("mean:", mean(s, na.rm = TRUE), "\n")    # na.rm stated explicitly
cat("median:", median(s, na.rm = TRUE), "\n")
cat("sd (n-1):", sd(s, na.rm = TRUE), "\n")
set.seed(42)                    # seed only because draws follow
cat("runif seed 42:", round(runif(5), 4), "\n")
