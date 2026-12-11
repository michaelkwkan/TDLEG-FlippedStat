# AI-generated code, checked by running. Topic 5.2 region counts.
# Run from this topic folder: Rscript code/region_counts.R
cat(R.version.string, "\n")
d <- read.csv("data/t5_2_commute_synthetic.csv")  # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
cat("missing values:", sum(is.na(d)), "\n")         # check before computing
cat("mtr values:", sort(unique(d$mtr)), " bus values:", sort(unique(d$bus)), "\n")
both <- sum(d$mtr == 1 & d$bus == 1); mtr_only <- sum(d$mtr == 1 & d$bus == 0)
bus_only <- sum(d$mtr == 0 & d$bus == 1); neither <- sum(d$mtr == 0 & d$bus == 0)
cat("both:", both, " MTR only:", mtr_only, "\n")
cat("bus only:", bus_only, " neither:", neither, "\n")
cat("regions sum to:", both + mtr_only + bus_only + neither, "\n")  # must equal n
cat("MTR margin:", sum(d$mtr == 1), " bus margin:", sum(d$bus == 1), "\n")
cat("at least one:", both + mtr_only + bus_only, "\n")  # not the margin sum
cat("margin sum (double-counts both):", sum(d$mtr == 1) + sum(d$bus == 1), "\n")
cat("not both:", nrow(d) - both, "\n")
print(table(d$mtr, d$bus))  # rows: mtr 0/1; columns: bus 0/1
