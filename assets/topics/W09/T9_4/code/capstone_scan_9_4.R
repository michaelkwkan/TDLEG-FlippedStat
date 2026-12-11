# AI-generated code, checked by running (Topic 9.4, synthetic data only)
waits <- read.csv("data/pilot_waits_synthetic.csv")  # blank wait_min = NA
scan <- read.csv("data/source_scan_synthetic.csv", na.strings = "")
cat("R version:", R.version.string, "\n")
cat("waits rows =", nrow(waits), " missing wait_min =",
    sum(is.na(waits$wait_min)), " valid n =", sum(!is.na(waits$wait_min)), "\n")
cat("scan rows =", nrow(scan), " missing pinpoint =",
    sum(is.na(scan$pinpoint_found)), " missing minutes =",
    sum(is.na(scan$minutes_to_check)), "\n")
w <- waits$wait_min[!is.na(waits$wait_min)]
cat("wait mean =", mean(w), " sd (n-1) =", sd(w), " median =", median(w), "\n")
print(quantile(w, c(0.25, 0.75)))  # default type 7
print(tapply(waits$wait_min, waits$period,
             function(x) c(n = sum(!is.na(x)), mean = mean(x, na.rm = TRUE),
                           sd = sd(x, na.rm = TRUE))))
# Welch two-sample t interval (unpooled; var.equal = FALSE is the default)
print(t.test(wait_min ~ period, data = waits, var.equal = FALSE))
cat("kept =", sum(scan$verdict == "kept"), "of", nrow(scan), "\n")
print(table(scan$role, scan$verdict))
# Wilson score interval for the kept proportion (named method)
print(prop.test(sum(scan$verdict == "kept"), nrow(scan), correct = FALSE)$conf.int)
cat("minutes median =", median(scan$minutes_to_check, na.rm = TRUE), "\n")
print(quantile(scan$minutes_to_check, c(0.25, 0.75), na.rm = TRUE))
