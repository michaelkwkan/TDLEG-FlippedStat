# AI-generated code, checked by running. Topic 1.3.
# Run from topic folder: Rscript code/scales_summaries.R
cat(R.version.string, "\n")
f <- read.csv("data/faculty_survey_synthetic.csv")
s <- read.csv("data/satisfaction_synthetic.csv")
cat("faculty rows:", nrow(f),
    "missing faculty:", sum(is.na(f$faculty)), "\n")
cat("satisfaction rows:", nrow(s), "missing:",
    sum(is.na(s$satisfaction_code)), "\n")
lev_f <- c("Arts", "Science", "Medicine")
tab <- table(factor(f$faculty, levels = lev_f))
cat("faculty counts:",
    paste(names(tab), tab, collapse = ", "), "\n")
cat("faculty proportions:", paste(names(tab),
    round(prop.table(tab), 3), collapse = ", "), "\n")
cat("mode faculty:", names(tab)[which.max(tab)], "\n")
cat("mean faculty code (trap):",
    mean(f$faculty_code), "\n")
relabel <- c(Arts = 3, Science = 1, Medicine = 2)
cat("mean after relabelling (trap):",
    mean(relabel[f$faculty]), "\n")
lev <- c("Very dissatisfied", "Dissatisfied",
         "Neutral", "Satisfied", "Very satisfied")
o <- ordered(s$satisfaction_label, levels = lev)
stab <- table(o)
cat("satisfaction counts:",
    paste(stab, collapse = ", "), "\n")
cat("satisfaction proportions:", paste(
    round(prop.table(stab), 3), collapse = ", "), "\n")
cum <- cumsum(prop.table(stab))
cat("cumulative proportions:",
    paste(round(cum, 3), collapse = ", "), "\n")
cat("median category:",
    lev[which(cum >= 0.5)[1]], "\n")
cat("mean satisfaction code (trap):",
    mean(s$satisfaction_code), "\n")
recode <- c(1, 2, 3, 4, 10)[s$satisfaction_code]
cat("mean after recoding 1,2,3,4,10 (trap):",
    mean(recode), "\n")
cat("factor() alone orders levels as:", paste(
  levels(factor(s$satisfaction_label)),
  collapse = " | "), "\n")
