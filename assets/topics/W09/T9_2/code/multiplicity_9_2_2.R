# AI-generated code, checked by running (R 4.3.3). No randomness: no seed.
d <- read.csv("data/recovery_counts_synthetic.csv")
cat("rows:", nrow(d), " patients:", sum(d$n),
    " missing cells:", sum(is.na(d)), "\n")
tabs <- list(young = c(45,50,160,200), old = c(120,200,25,50),
             crude = c(165,250,185,250))  # new rec/n, standard rec/n
wald <- function(v) {  # two-proportion z, unpooled (Wald) SE
  p1 <- v[1]/v[2]; p2 <- v[3]/v[4]
  se <- sqrt(p1*(1-p1)/v[2] + p2*(1-p2)/v[4]); z <- (p1-p2)/se
  c(diff = p1-p2, se = se, z = z, p = 2*pnorm(-abs(z)))
}
res <- t(sapply(tabs, wald)); print(round(res, 4))
p <- res[, "p"]
cat("Bonferroni", round(p.adjust(p, "bonferroni"), 4), "\n")
cat("Holm      ", round(p.adjust(p, "holm"), 4), "\n")
young <- matrix(c(45,5,160,40), nrow = 2, byrow = TRUE)
cat("young Fisher exact p", round(fisher.test(young)$p.value, 4),
    " exact OR CI", round(fisher.test(young)$conf.int, 3), "\n")
cat("young chisq default (Yates) p",
    round(chisq.test(young)$p.value, 4), "\n")
cat("young chisq correct=FALSE (pooled score) p",
    round(chisq.test(young, correct = FALSE)$p.value, 4), "\n")
cat("min p", round(min(p), 4), " Bonferroni bound", round(3*min(p), 4),
    " independence benchmark", round(1-(1-min(p))^3, 4), "\n")
