# AI-generated code, checked by running. Topic 3.3 measures of centre.
# Run from this topic folder: Rscript code/centre_measures.R
cat(R.version.string, "\n")
d <- read.csv("data/commute_synthetic.csv")          # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
x <- d$commute_min[d$commute_min != -99]            # -99 = missing code
cat("missing commute_min:", sum(d$commute_min == -99), "\n")
cat("valid n:", length(x), "\n")
cat("mean:", mean(x), "\n")                         # total / n
cat("median:", median(x), "\n")                     # middle of sorted x
tab <- table(d$transport_mode)                      # base R has no mode()
print(tab)
cat("mode of transport_mode:", names(tab)[which.max(tab)], "\n")
cat("10% trimmed mean:", mean(x, trim = 0.1), "\n") # drops floor(0.1*n)=1 each end
h <- read.csv("data/halls_synthetic.csv")
cat("weighted mean sleep:", weighted.mean(h$mean_sleep_h, h$residents), "\n")
cat("unweighted mean of hall means:", mean(h$mean_sleep_h), "\n")
# Assumption/context check: is the distribution skewed?
cat("mean - median:", mean(x) - median(x), "(positive: right skew)\n")
