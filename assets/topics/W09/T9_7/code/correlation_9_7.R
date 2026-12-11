# AI-generated code, checked by running (Topic 9.7, synthetic data only)
heat <- read.csv("data/heat_demand_synthetic.csv")
cat("R version:", R.version.string, "\n")
cat("n =", nrow(heat), " missing temp =", sum(is.na(heat$temp_c)),
    " missing demand =", sum(is.na(heat$demand_index)), "\n")
print(cor(heat$temp_c, heat$demand_index, method = "pearson"))
print(cor.test(heat$temp_c, heat$demand_index, method = "pearson"))
print(cor.test(heat$temp_c, heat$demand_index, method = "spearman",
               exact = FALSE))  # normal approx.; ties would warn otherwise
app <- read.csv("data/applicants60_synthetic.csv")
adm <- subset(app, entrance_x >= 55)
cat("applicants n =", nrow(app), " admitted n =", nrow(adm), "\n")
cat("r full =", cor(app$entrance_x, app$performance_y), "\n")
cat("r admitted =", cor(adm$entrance_x, adm$performance_y), "\n")
cat("SD x full =", sd(app$entrance_x), " SD x admitted =",
    sd(adm$entrance_x), "\n")
cloud <- read.csv("data/base_cloud_synthetic.csv")
base <- subset(cloud, kind == "base")
both <- rbind(base, subset(cloud, kind == "aligned_far"))
cat("base r =", cor(base$x, base$y),
    " with far point r =", cor(both$x, both$y), "\n")
cat("base rho =", cor(base$x, base$y, method = "spearman"),
    " with far point rho =", cor(both$x, both$y, method = "spearman"), "\n")
