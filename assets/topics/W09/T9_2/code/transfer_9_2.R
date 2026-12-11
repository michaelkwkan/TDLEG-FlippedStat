# Method-transfer answer code, checked by running (R 4.3.3). No seed needed.
d <- read.csv("data/transfer_tutoring_synthetic.csv")
cat("rows:", nrow(d), " students:", sum(d$n),
    " missing cells:", sum(is.na(d)), "\n")
d$rate <- d$passed / d$n; print(d, row.names = FALSE)
get <- function(band, prog) d[d$prior_band == band & d$programme == prog, ]
for (band in c("high", "low")) {
  a <- get(band, "tutoring"); b <- get(band, "usual")
  se <- sqrt(a$rate*(1-a$rate)/a$n + b$rate*(1-b$rate)/b$n)
  cat(band, "diff", round(a$rate-b$rate,4), "Wald SE", round(se,4),
      "p", round(2*pnorm(-abs((a$rate-b$rate)/se)),4), "\n")
}
crude <- aggregate(cbind(passed, n) ~ programme, data = d, sum)
crude$rate <- crude$passed / crude$n; print(crude, row.names = FALSE)
adj <- c(tutoring = .5*get("high","tutoring")$rate + .5*get("low","tutoring")$rate,
         usual = .5*get("high","usual")$rate + .5*get("low","usual")$rate)
var_adj <- .25*sum(sapply(c("high","low"), function(band) {
  a <- get(band,"tutoring"); b <- get(band,"usual")
  a$rate*(1-a$rate)/a$n + b$rate*(1-b$rate)/b$n }))
se <- sqrt(var_adj); diff <- adj[1] - adj[2]
cat("standardised", round(adj,4), "diff", round(diff,4), "Wald SE", round(se,4),
    "p", round(2*pnorm(-abs(diff/se)),4),
    "95% Wald CI", round(diff + c(-1,1)*1.96*se,4), "\n")
low <- matrix(c(110,90,40,60), nrow=2, byrow=TRUE)
cat("low Fisher exact p", round(fisher.test(low)$p.value,4),
    " chisq Yates default p", round(chisq.test(low)$p.value,4), "\n")
