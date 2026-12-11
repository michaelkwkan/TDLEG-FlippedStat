# AI-generated code, checked by running. Topic 2.4: SRS from a frame.
# Run from this topic folder: Rscript code/srs_frame.R
cat(R.version.string, "\n")
d <- read.csv("data/park_frame_synthetic.csv")   # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
cat("missing exercise_min (-99):", sum(d$exercise_min == -99), "\n")
cat("duplicate resident_id rows:", sum(duplicated(d$resident_id)), "\n")
cat("ineligible rows:", sum(d$eligible != "yes"), "\n")
f <- d[d$eligible == "yes", ]                    # drop ineligible rows
f <- f[!duplicated(f$resident_id), ]             # keep first copy of each id
cat("clean frame N:", nrow(f), "\n")
cat("frame support proportion:", mean(f$supports_park), "\n")
set.seed(2026)                                   # R's own RNG algorithm
idx <- sample(nrow(f), 36)                       # replace = FALSE by default
s <- f[idx, ]
cat("sample n:", nrow(s), " inclusion prob:", 36 / nrow(f), "\n")
cat("sample support proportion:", mean(s$supports_park), "\n")
cat("sample district counts:\n"); print(table(s$district))
cat("frame district counts:\n"); print(table(f$district))
ex <- s$exercise_min[s$exercise_min != -99]      # drop missing code
cat("sample exercise mean, valid", length(ex), ":", mean(ex), "\n")
