# AI-generated code, checked by running. Topic 2.7 small cells.
# Run from this topic folder: Rscript code/small_cells.R
cat(R.version.string, "\n")
d <- read.csv("data/survey_synthetic.csv", stringsAsFactors = FALSE)
cat("rows in file:", nrow(d), "\n")                 # diagnostics first
cat("missing faculty:", sum(is.na(d$faculty) | d$faculty == ""), "\n")
cat("missing year:", sum(is.na(d$year)), "\n")
fac <- c("Arts", "Business", "Engineering", "Medicine",
         "Science", "Social Science")               # keep all levels
tab <- table(factor(d$faculty, levels = fac),
             factor(d$year, levels = 1:4))          # zeros kept
print(tab)
occ <- tab[tab > 0]                                 # occupied cells only
cat("cells:", length(tab), " occupied:", length(occ),
    " empty:", sum(tab == 0), "\n")
cat("occupied below 5:", sum(occ < 5),
    " singletons (size 1):", sum(tab == 1), "\n")
cat("occupied below 3 (follow-up):", sum(occ < 3), "\n")
supp <- ifelse(tab < 5 & tab > 0, "<5", as.character(tab))
cat("suppressed table (occupied cells below 5 shown as <5):\n")
print(matrix(supp, nrow = 6, dimnames = dimnames(tab)), quote = FALSE)
merged <- cbind(tab[, 1], tab[, 2], tab[, 3] + tab[, 4])  # merge Y3+Y4
cat("after merging Years 3-4: occupied:", sum(merged > 0),
    " occupied below 5:", sum(merged > 0 & merged < 5), "\n")
# No randomness: no seed needed. Threshold 5 = policy choice, not law.
