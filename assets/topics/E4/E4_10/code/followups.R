# AI-generated code, checked by running (R 4.3.3, base R)
d <- read.csv("data/baskets_synthetic.csv"); n <- nrow(d)
rule <- function(a, b, d) {
  both <- sum(d[[a]] == 1 & d[[b]] == 1)
  c(both = both, support = both / nrow(d),
    confidence = both / sum(d[[a]]),
    lift = (both / nrow(d)) / (mean(d[[a]]) * mean(d[[b]])))
}
cat("F1 sauce->noodles at support >= 0.04:\n")
print(round(rule("xo_sauce", "instant_noodles", d), 3))
cat("F2 bun->noodles vs noodle base rate:\n")
print(round(rule("pineapple_bun", "instant_noodles", d), 3))
cat("noodle base rate:", mean(d$instant_noodles), "\n")
cat("F3 tea->bun by time half (rows 1-100, 101-200):\n")
print(round(rule("milk_tea", "pineapple_bun", d[1:100, ]), 3))
print(round(rule("milk_tea", "pineapple_bun", d[101:200, ]), 3))
