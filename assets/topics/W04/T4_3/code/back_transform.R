# 4.3.3 Back-transform: geometric mean, median, ratios (base R)
cat(R.version.string, "\n")
d <- read.csv("data/income_synthetic.csv")
x <- d$monthly_income_hkd_thousand
cat(sprintf("rows=%d missing=%d valid n=%d\n", nrow(d), sum(is.na(x)), sum(!is.na(x))))
gm <- 10^mean(log10(x))
cat(sprintf("mean log10=%.4f -> geometric mean=%.2f HK$k\n", mean(log10(x)), gm))
cat(sprintf("arithmetic mean=%.2f median=%.2f HK$k; AM/GM=%.3f\n",
            mean(x), median(x), mean(x)/gm))
cat(sprintf("back-transformed median of logs=%.3f; via sqrt=%.3f HK$k\n",
            10^median(log10(x)), median(sqrt(x))^2))
cat(sprintf("log10 diff 0.1 -> ratio %.4f (+%.1f%% geometric mean)\n",
            10^0.1, 100*(10^0.1-1)))
s_ln <- sd(log(x))  # R sd() divides by n-1
sig <- s_ln*sqrt((length(x)-1)/length(x))  # divide-by-n version
cat(sprintf("sd(ln x) n-1=%.4f, by n=%.4f; exp(sigma^2/2)=%.3f (approx AM/GM)\n",
            s_ln, sig, exp(sig^2/2)))
