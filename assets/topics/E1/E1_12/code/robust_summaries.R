# Robust summaries for synthetic rents (base R)
d <- read.csv("data/rents_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
rent <- d$rent_hkd
cat(sprintf("n %d mean %.0f sd %.0f median %.0f\n",
            length(rent), mean(rent), sd(rent), median(rent)))
# quantile() defaults to type 7 (linear interpolation)
q <- quantile(rent, c(0.25, 0.75), names = FALSE)
cat(sprintf("Q1 %.0f Q3 %.0f IQR %.0f trimmed mean %.0f\n",
            q[1], q[2], q[2] - q[1], mean(rent, trim = 0.1)))
rent2 <- rent; rent2[rent2 == max(rent2)] <- 30000
q2 <- quantile(rent2, c(0.25, 0.75), names = FALSE)
cat(sprintf("max->30000: mean %.0f sd %.0f median %.0f IQR %.0f\n",
            mean(rent2), sd(rent2), median(rent2), q2[2] - q2[1]))
cat(R.version.string, "\n")
