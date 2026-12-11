# Proxy audit: selection rates by group for a Z-only rule (base R)
df <- read.csv("data/proxy_rule_synthetic.csv")
cat("rows:", nrow(df), " missing per column:\n"); print(colSums(is.na(df)))
rates <- tapply(df$selected, df$group, mean)
counts <- tapply(df$selected, df$group, sum); ns <- table(df$group)
for (g in c("A", "B")) {
  cat(sprintf("group %s selected %d of %d, rate %.2f\n", g, counts[[g]], ns[[g]], rates[[g]]))
}
cat(sprintf("selection-rate ratio A/B: %.2f\n", rates[["A"]] / rates[["B"]]))
cat(sprintf("share of Z=1 rows in group A: %.2f\n", mean(df$group[df$proxy_z == 1] == "A")))
