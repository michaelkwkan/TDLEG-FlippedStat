# AI-generated code, checked by running (R 4.3.3, base R). Topic folder.
d <- read.csv("data/class_gains_synthetic.csv")
cat("rows:", nrow(d), " classes:", length(unique(d$class_id)), "\n")
cat("missing (-999):", sum(d$gain_marks == -999), "\n")
ok <- d[d$gain_marks != -999, ]          # -999 is a code, not a gain
cat("analysed:", nrow(ok), "\n")
cat("means by method:\n"); print(round(tapply(ok$gain_marks,
    ok$method, mean), 4))
cat("sd all gains (n-1):", sprintf("%.4f", sd(ok$gain_marks)), "\n")
# WRONG unit: students as if independent. t.test defaults to Welch
# (var.equal = FALSE), i.e. unpooled standard error.
tt <- t.test(gain_marks ~ method, data = ok)
cat("naive Welch diff (new-std):", sprintf("%.4f",
    mean(ok$gain_marks[ok$method == "new"]) -
    mean(ok$gain_marks[ok$method == "standard"])), "\n")
cat("naive Welch SE, p:", sprintf("%.4f", tt$stderr),
    sprintf("%.4f", tt$p.value), "\n")
cm <- aggregate(gain_marks ~ class_id + method, data = ok, mean)
cat("class means:\n"); print(round(cm$gain_marks, 4))
tc <- t.test(gain_marks ~ method, data = cm)   # honest unit: 8 classes
cat("class Welch diff (new-std):", sprintf("%.4f",
    mean(cm$gain_marks[cm$method == "new"]) -
    mean(cm$gain_marks[cm$method == "standard"])), "\n")
cat("class Welch SE, p:", sprintf("%.4f", tc$stderr),
    sprintf("%.4f", tc$p.value), "\n")
