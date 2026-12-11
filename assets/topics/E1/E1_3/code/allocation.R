# Allocation: complete + blocked randomisation (base R)
d <- read.csv("data/runners_baseline_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat(sprintf("baseline mean %.2f SD %.2f\n",
            mean(d$baseline_s), sd(d$baseline_s)))
set.seed(2026)
drink <- sort(sample(d$runner_id, 20))
placebo <- sort(setdiff(d$runner_id, drink))
cat("complete: drink n =", length(drink), drink, "\n")
m <- d$baseline_s; names(m) <- d$runner_id
cat(sprintf("baseline diff drink-placebo: %.2f s\n",
            mean(m[as.character(drink)]) -
            mean(m[as.character(placebo)])))
ranked <- d$runner_id[order(d$baseline_s)]
fast <- ranked[1:20]; slow <- ranked[21:40]
set.seed(2026)
blocked <- sort(c(sample(fast, 10), sample(slow, 10)))
rest <- sort(setdiff(d$runner_id, blocked))
cat("blocked drink n =", length(blocked), blocked, "\n")
cat("blocked fast/slow in drink:",
    sum(blocked %in% fast), sum(blocked %in% slow), "\n")
cat(sprintf("blocked baseline diff: %.2f s\n",
            mean(m[as.character(blocked)]) -
            mean(m[as.character(rest)])))
cat(R.version.string, "\n")
