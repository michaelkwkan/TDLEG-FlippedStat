# AI-generated code, checked by running (Rscript, base R only).
# Run from the topic folder: Rscript code/counting_teams.R
cat(R.version.string, "\n")
d <- read.csv("data/t5_4_society_synthetic.csv")
cat("rows:", nrow(d), " missing senior:", sum(is.na(d$senior)), "\n")
n <- nrow(d); seniors <- sum(d$senior == 1); others <- n - seniors
total <- choose(n, 3)
none <- choose(others, 3)
at_least_one <- total - none
cat("members:", n, " seniors:", seniors, " non-seniors:", others, "\n")
cat("unordered teams total:", total, "\n")
cat("teams with no senior:", none, "\n")
cat("teams with at least one senior:", at_least_one, "\n")
cat("P(at least one senior) =", at_least_one, "/", total,
    "=", round(at_least_one / total, 4), "\n")
# Enumeration cross-check: combn lists every unordered team once.
teams <- combn(d$member, 3, simplify = FALSE)
enum_none <- sum(sapply(teams, function(t) sum(d$senior[t]) == 0))
cat("enumeration check: teams =", length(teams),
    " no-senior teams =", enum_none, "\n")
cat("ordered triples (for contrast):", n * (n - 1) * (n - 2), "\n")
