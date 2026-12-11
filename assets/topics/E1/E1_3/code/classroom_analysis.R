# Classroom trial: naive vs class-level analysis (base R)
d <- read.csv("data/classroom_gain_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(aggregate(gain_points ~ method, d,
      function(x) c(students = length(x))))
cat("classes per method:\n")
print(tapply(d$class_id, d$method, function(x) length(unique(x))))
new <- d$gain_points[d$method == "new_method"]
usual <- d$gain_points[d$method == "usual"]
nv <- t.test(new, usual)  # R default: Welch (var.equal = FALSE)
cat(sprintf("naive Welch diff %.2f 95%% CI (%.2f, %.2f) p %.5f\n",
            mean(new) - mean(usual),
            nv$conf.int[1], nv$conf.int[2], nv$p.value))
cm <- aggregate(gain_points ~ class_id + method, d, mean)
print(cm[order(cm$class_id), ], row.names = FALSE)
a <- cm$gain_points[cm$method == "new_method"]
b <- cm$gain_points[cm$method == "usual"]
cl <- t.test(a, b)        # class-level Welch, 4 v 4 class means
cat(sprintf("class-level Welch diff %.2f 95%% CI (%.2f, %.2f) p %.4f\n",
            mean(a) - mean(b), cl$conf.int[1], cl$conf.int[2], cl$p.value))
# lm on class means: reference level is alphabetical ("new_method")
print(round(coef(summary(lm(gain_points ~ method, cm))), 3))
cat(R.version.string, "\n")
