# E2.5.1 independent tables: review session + tasting (synthetic)
rev <- read.csv("data/review_session_synthetic.csv")
tas <- read.csv("data/tasting_synthetic.csv")
cat("rows review/tasting:", nrow(rev), nrow(tas),
    " missing:", sum(is.na(rev)) + sum(is.na(tas)), "\n")
tab1 <- table(factor(rev$attended, c("yes","no")),
              factor(rev$passed, c(1,0)))
tab2 <- table(factor(tas$group, c("sample","control")),
              factor(tas$prefer_new, c(1,0)))
print(tab1); print(tab2)
plain <- chisq.test(tab1, correct = FALSE)   # Pearson, no Yates
yates <- chisq.test(tab1)                    # default: Yates on
cat(sprintf("expected counts: %s\n",
    paste(round(plain$expected, 1), collapse = " ")))
cat(sprintf("Pearson no Yates: X2=%.4f df=%d p=%.6f\n",
    plain$statistic, plain$parameter, plain$p.value))
cat(sprintf("Pearson Yates (R default): X2=%.4f p=%.6f\n",
    yates$statistic, yates$p.value))
f1 <- fisher.test(tab1); f2 <- fisher.test(tab2)
cat(sprintf("Fisher review: p=%.6f cond. OR=%.4f exact CI (%.4f, %.4f)\n",
    f1$p.value, f1$estimate, f1$conf.int[1], f1$conf.int[2]))
cat(sprintf("Fisher tasting: p=%.6f cond. OR=%.4f exact CI (%.4f, %.1f)\n",
    f2$p.value, f2$estimate, f2$conf.int[1], f2$conf.int[2]))
or_wald <- function(t) {  # sample OR, Wald log-scale 95% CI
  est <- t[1,1]*t[2,2] / (t[1,2]*t[2,1])
  se <- sqrt(sum(1/t)); c(est, exp(log(est) + c(-1,1)*1.96*se)) }
cat(sprintf("review sample OR=%.4f Wald CI (%.4f, %.4f)\n",
    or_wald(tab1)[1], or_wald(tab1)[2], or_wald(tab1)[3]))
cat(sprintf("tasting sample OR=%.1f Wald CI (%.4f, %.2f)\n",
    or_wald(tab2)[1], or_wald(tab2)[2], or_wald(tab2)[3]))
p1 <- 96/120; p2 <- 48/80
se_rd <- sqrt(p1*(1-p1)/120 + p2*(1-p2)/80)
cat(sprintf("risk difference=%.4f unpooled Wald CI (%.4f, %.4f)\n",
    p1-p2, (p1-p2)-1.96*se_rd, (p1-p2)+1.96*se_rd))
cat(sprintf("Cramer's V (uncorrected Pearson)=%.4f\n",
    sqrt(plain$statistic/200)))
cat(R.version.string, "\n")
