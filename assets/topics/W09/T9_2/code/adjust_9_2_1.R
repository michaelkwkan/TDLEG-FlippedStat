# AI-generated code, checked by running (R 4.3.3). No randomness: no seed.
d <- read.csv("data/recovery_counts_synthetic.csv")
cat("rows:", nrow(d), " patients:", sum(d$n),
    " missing cells:", sum(is.na(d)), "\n")
d$rate <- d$recovered / d$n
print(d, row.names = FALSE)
get <- function(age, trt) d[d$age_group == age & d$treatment == trt, ]
diff_se <- function(a, b) {  # Wald, unpooled SE for a rate difference
  c(diff = a$rate - b$rate,
    se = sqrt(a$rate*(1-a$rate)/a$n + b$rate*(1-b$rate)/b$n))
}
for (age in c("young", "old")) {
  r <- diff_se(get(age, "new"), get(age, "standard"))
  cat(age, "diff", round(r[1], 4), "Wald SE", round(r[2], 4), "\n")
}
crude <- aggregate(cbind(recovered, n) ~ treatment, data = d, sum)
crude$rate <- crude$recovered / crude$n
print(crude, row.names = FALSE)
w <- c(young = 0.5, old = 0.5)  # combined-population standard
adj <- sapply(c("new", "standard"), function(trt)
  sum(w * d$rate[d$treatment == trt][order(d$age_group[d$treatment == trt] != "young")]))
var_adj <- sum(w^2 * sapply(c("young", "old"), function(age) {
  a <- get(age, "new"); b <- get(age, "standard")
  a$rate*(1-a$rate)/a$n + b$rate*(1-b$rate)/b$n }))
se <- sqrt(var_adj); z <- (adj[1] - adj[2]) / se
cat("standardised new", adj[1], "standard", adj[2], "diff", adj[1]-adj[2], "\n")
cat("Wald SE", round(se, 4), "z", round(z, 3),
    "p", round(2*pnorm(-abs(z)), 4),
    "95% Wald CI", round(adj[1]-adj[2] + c(-1,1)*1.96*se, 4), "\n")
arr <- array(c(45,160,5,40, 120,25,80,25), dim = c(2,2,2))
cat("CMH correct=FALSE p", round(mantelhaen.test(arr, correct=FALSE)$p.value, 4),
    " common OR", round(mantelhaen.test(arr, correct=FALSE)$estimate, 4), "\n")
cat("CMH default correct=TRUE p", round(mantelhaen.test(arr)$p.value, 4), "\n")
