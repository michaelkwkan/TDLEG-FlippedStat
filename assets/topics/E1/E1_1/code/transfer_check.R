# AI-generated code, checked by running (R 4.3.3, base R). Topic folder.
d <- read.csv("data/ferry_delays_synthetic.csv")
cat("rows:", nrow(d), " sailings:",
    length(unique(d$sailing_id)), "\n")
cat("missing (-999):", sum(d$delay_min == -999), "\n")
ok <- d[d$delay_min != -999, ]           # -999 is a code, not a delay
cat("analysed:", nrow(ok), "\n")
cat("means by routine:\n"); print(round(tapply(ok$delay_min,
    ok$routine, mean), 4))
cat("sd all delays (n-1):", sprintf("%.4f", sd(ok$delay_min)), "\n")
# WRONG unit: passengers as if independent. Welch is R's default.
tt <- t.test(delay_min ~ routine, data = ok)
cat("naive Welch diff (new-current):", sprintf("%.4f",
    mean(ok$delay_min[ok$routine == "new"]) -
    mean(ok$delay_min[ok$routine == "current"])), "\n")
cat("naive Welch SE, p:", sprintf("%.4f", tt$stderr),
    sprintf("%.4f", tt$p.value), "\n")
sm <- aggregate(delay_min ~ sailing_id + routine, data = ok, mean)
cat("sailing means:\n"); print(round(sm$delay_min, 4))
ts <- t.test(delay_min ~ routine, data = sm)  # honest unit: 12 sailings
cat("sailing Welch diff (new-current):", sprintf("%.4f",
    mean(sm$delay_min[sm$routine == "new"]) -
    mean(sm$delay_min[sm$routine == "current"])), "\n")
cat("sailing Welch SE, p:", sprintf("%.4f", ts$stderr),
    sprintf("%.4f", ts$p.value), "\n")
