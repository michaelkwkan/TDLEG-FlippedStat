# AI-generated code, checked by running. Topic 1.2 sleep and PM2.5.
# Run from this topic folder: Rscript code/sleep_pm25_summaries.R
cat(R.version.string, "\n")
s <- read.csv("data/sleep_synthetic.csv")    # synthetic teaching data
cat("sleep rows in file:", nrow(s), "\n")
x <- s$sleep_h[s$sleep_h != -99]             # -99 = missing code
cat("missing sleep_h:", sum(s$sleep_h == -99), "valid n:", length(x), "\n")
cat("sleep mean:", mean(x), "median:", median(x), "\n")
cat("sleep range:", max(x) - min(x), "sd (n-1):", sd(x), "\n")
p <- read.csv("data/pm25_synthetic.csv")     # synthetic teaching data
cat("PM2.5 rows in file:", nrow(p), "\n")
y <- p$pm25_ug_m3[p$pm25_ug_m3 != -99]       # -99 = missing code
cat("missing pm25:", sum(p$pm25_ug_m3 == -99), "valid n:", length(y), "\n")
cat("PM2.5 mean:", mean(y), "median:", median(y), "\n")
cat("PM2.5 range:", max(y) - min(y), "sd (n-1):", sd(y), "\n")
cat("PM2.5 above 35:", sum(y > 35), "of", length(y), "\n")
# No randomness is used, so no seed is needed.
