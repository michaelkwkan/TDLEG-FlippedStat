# Interpretation (Topic E3.11): permutation importance and PDP.
# AI-generated code, checked by running (R 4.3.3, base R only;
# pROC is not installed, so AUC is computed from ranks by hand).
# The already fitted ensemble is loaded from its shipped trees and
# traversed by hand -- the model is not refitted.
# Run from the topic folder: Rscript code/interpretation.R
cat(R.version.string, "| base R only\n")
d <- read.csv("data/early_alert_validation_synthetic.csv")
NAMES <- c("attendance", "prior", "lms", "commute", "sleep",
           "parttime", "tutorial_att", "societies")
X <- as.matrix(d[, NAMES]); y <- d$need_support
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " need_support:", sum(y), " rate:", round(mean(y), 3), "\n")
trees <- read.csv("data/early_alert_model_trees.csv")
cat("fitted trees loaded:", length(unique(trees$tree)),
    " nodes:", nrow(trees), " (model not refitted)\n")
TREES <- lapply(split(trees, trees$tree), function(g) {
  g <- g[order(g$node), ]
  g$feat <- match(g$feature, NAMES)  # NA at leaves
  g
})
predict_scores <- function(X) {
  total <- numeric(nrow(X)); rows <- seq_len(nrow(X))
  for (g in TREES) {
    node <- rep(1L, nrow(X))  # root is node 1
    for (step in 1:3) {  # depth-3 trees: at most 3 splits
      f <- g$feat[node]
      active <- !is.na(f)
      if (!any(active)) break
      vals <- X[cbind(rows, ifelse(active, f, 1))]
      go_left <- vals <= g$threshold[node]
      node <- ifelse(active,
                     ifelse(go_left, g$left[node], g$right[node]),
                     node)
    }
    total <- total + g$prob[node]
  }
  total / length(TREES)
}
auc <- function(y, s) {  # rank form; rank() averages ties
  r <- rank(s); n1 <- sum(y); n0 <- length(y) - n1
  (sum(r[y == 1]) - n1 * (n1 + 1) / 2) / (n1 * n0)
}
base_p <- predict_scores(X)
base_auc <- auc(y, base_p)
base_brier <- mean((base_p - y)^2)
cat(sprintf("base AUC: %.3f  base Brier: %.3f\n",
            base_auc, base_brier))
set.seed(7)  # shuffling is random: seed fixed (R generator)
results <- list(); drops <- list()
for (j in seq_along(NAMES)) {  # fixed order, 20 repeats each
  da <- db <- numeric(20)
  for (k in 1:20) {
    Xp <- X; Xp[, j] <- sample(Xp[, j])
    pp <- predict_scores(Xp)
    da[k] <- base_auc - auc(y, pp)
    db[k] <- mean((pp - y)^2) - base_brier
  }
  drops[[NAMES[j]]] <- da
  # sd20 uses denominator 20, matching the slide table; R's sd()
  # would use denominator 19 (shown separately below).
  results[[NAMES[j]]] <- c(mean(da),
                           sqrt(mean((da - mean(da))^2)),
                           mean(db))
}
for (name in names(sort(sapply(results, `[`, 1),
                        decreasing = TRUE))) {
  v <- results[[name]]
  cat(sprintf("%-15s dAUC %+.3f  sd20 %.3f  dBrier %+.4f\n",
              name, v[1], v[2], v[3]))
}
da <- numeric(20)
for (k in 1:20) {  # joint: same row order for both columns
  Xp <- X; idx <- sample(nrow(X))
  Xp[, c(1, 7)] <- X[idx, c(1, 7)]
  da[k] <- base_auc - auc(y, predict_scores(Xp))
}
cat(sprintf(paste0("joint attendance+tutorial_att dAUC %+.3f  ",
                   "(sum of singles %.3f)\n"), mean(da),
            results$attendance[1] + results$tutorial_att[1]))
cat(sprintf(paste0("prior sd with denominator 19 (R sd()): %.3f",
                   "  vs denominator 20: %.3f\n"),
            sd(drops$prior), results$prior[2]))
for (name in c("prior", "societies")) {  # follow-up: 5 repeats
  d5 <- drops[[name]][1:5]
  cat(sprintf("follow-up 5 repeats %s: dAUC %+.3f  sd20 %.3f\n",
              name, mean(d5),
              sqrt(mean((d5 - mean(d5))^2))))
}
da <- numeric(20)
for (k in 1:20) {  # follow-up: independent orders, not joint
  Xp <- X
  Xp[, 1] <- sample(Xp[, 1]); Xp[, 7] <- sample(Xp[, 7])
  da[k] <- base_auc - auc(y, predict_scores(Xp))
}
cat(sprintf("follow-up independent pair shuffle dAUC %+.3f\n",
            mean(da)))
pdp <- function(j, grid) sapply(grid, function(v) {
  Xp <- X; Xp[, j] <- v; mean(predict_scores(Xp))
})
cat("PDP attendance 30/45/60/75/90:",
    paste(sprintf("%.3f", pdp(1, c(30, 45, 60, 75, 90))),
          collapse = " "), "\n")
for (s in c(1, 2, 6)) {  # students 1, 2, 6 (1-based, as in R)
  ice <- sapply(c(30, 45, 60, 75, 90), function(v) {
    Xp <- X[s, , drop = FALSE]; Xp[1, 1] <- v
    predict_scores(Xp)
  })
  cat(sprintf("ICE student %d: %s\n", s,
              paste(sprintf("%.3f", ice), collapse = " ")))
}
cat("PDP sleep 5/6/7/8/9:",
    paste(sprintf("%.3f", pdp(5, c(5, 6, 7, 8, 9))),
          collapse = " "), "\n")
