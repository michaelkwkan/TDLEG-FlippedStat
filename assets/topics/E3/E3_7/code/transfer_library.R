# Method transfer (Topic E3.7): library seats. Checked by running.
# R 4.3.3, rpart 4.1.23. Run from the topic folder.
suppressMessages(library(rpart))
cat(R.version.string, "| rpart", as.character(packageVersion("rpart")), "\n")
d <- read.csv("data/transfer_library_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)),
    " noseat:", sum(d$noseat), " rate:", round(mean(d$noseat), 3), "\n")
ctl <- rpart.control(maxdepth = 2, minsplit = 40, minbucket = 20,
                     cp = -1, xval = 0)
fit <- rpart(factor(noseat) ~ hour + week + floor, data = d,
             method = "class", parms = list(split = "gini"), control = ctl)
print(fit)
set.seed(7); fold <- sample(rep(1:5, length.out = nrow(d)))
for (dep in 1:3) {
  cc <- rpart.control(maxdepth = dep, minsplit = 40, minbucket = 20,
                      cp = -1, xval = 0)
  cv <- numeric(nrow(d))
  for (k in 1:5) {
    fk <- rpart(factor(noseat) ~ hour + week + floor,
                data = d[fold != k, ], method = "class", control = cc)
    cv[fold == k] <- predict(fk, d[fold == k, ], type = "prob")[, 2]
  }
  cat(sprintf("depth %d: CV_Brier=%.3f CV_acc=%.3f\n", dep,
              mean((cv - d$noseat)^2), mean((cv >= 0.5) == d$noseat)))
}
cat("constant-rate Brier:", round(mean(d$noseat) * (1 - mean(d$noseat)), 3), "\n")
