# AI-generated code, checked by running (R 4.3.3, base R only).
counts <- read.csv("data/postcheck_counts_synthetic.csv")
inputs <- read.csv("data/postcheck_inputs_synthetic.csv")
seeds <- read.csv("data/seed_accuracies_synthetic.csv")
cat("counts rows/cols:", nrow(counts), ncol(counts),
    "missing per column:", colSums(is.na(counts)), "\n")
v <- setNames(inputs$value, inputs$quantity)
cat(sprintf("Item 1 always-no baseline = %.3f (model %.3f)\n",
            1 - v[["item1_prevalence"]], v[["item1_model_accuracy"]]))
r <- counts[1, ]
cat(sprintf("Item 2 sensitivity = %d/%d = %.3f; precision = %d/%d = %.3f\n",
            r$tp, r$tp + r$fn, r$tp / (r$tp + r$fn),
            r$tp, r$tp + r$fp, r$tp / (r$tp + r$fp)))
cat(sprintf("Item 3 theory threshold = 1/(1+4) = %.3f\n",
            1 / (1 + v[["item3_cost_ratio_fn_to_fp"]])))
cat(sprintf("Item 5 standard error = sqrt(0.5*0.5/400) = %.3f\n",
            sqrt(v[["item5_proportion"]] * (1 - v[["item5_proportion"]]) /
                 v[["item5_sample_size"]])))
g <- c(v[["item6_group1_rows"]], v[["item6_group2_rows"]])
rate <- c(v[["item6_group1_rate"]], v[["item6_group2_rate"]])
cat(sprintf("Item 6 weighted rate = %.3f; unweighted mean = %.3f\n",
            sum(g * rate) / sum(g), mean(rate)))
cost <- counts$fp[-1] + v[["item7_cost_ratio_fn_to_fp"]] * counts$fn[-1]
cat(sprintf("Item 7 costs: A = %d, B = %d (A cheaper)\n", cost[1], cost[2]))
a <- seeds$accuracy
cat(sprintf("Item 8 seeds: mean %.4f, range %.3f to %.3f, sd %.4f\n",
            mean(a), min(a), max(a), sd(a)))
cat(sprintf("Item 8 median %.4f, Q3 (R quantile type 7) %.5f\n",
            median(a), quantile(a, 0.75, type = 7)))
