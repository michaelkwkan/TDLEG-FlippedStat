# AI-generated code, checked by running. Topic 4.8.
# Run from this topic folder: Rscript code/audit_exhibits.R
cat(R.version.string, "\n")
fa <- "data/exhibit_a_monthly_visits_synthetic.csv"
a <- read.csv(fa)                    # synthetic teaching data
cat("Exhibit A rows:", nrow(a),
    " missing:", sum(is.na(a$visits)), "\n")
cat("mean, default na.rm=FALSE:", mean(a$visits), "\n")
cat("recorded mean (na.rm=TRUE):",
    mean(a$visits, na.rm = TRUE), "\n")
cat("recorded median:", median(a$visits, na.rm = TRUE), "\n")
z <- ifelse(is.na(a$visits), 0, a$visits)   # zero-filled
cat("zero-filled mean:", round(mean(z), 4),
    " median:", median(z), "\n")
cat("December share %:",
    round(100 * 96 / sum(a$visits, na.rm = TRUE), 1), "\n")
fb <- "data/exhibit_b_waits_reconstruction_synthetic.csv"
b <- read.csv(fb)                    # reconstruction file
w <- b$wait_minutes[!is.na(b$wait_minutes)]
cat("Exhibit B rows:", nrow(b),
    " missing:", sum(is.na(b$wait_minutes)), "\n")
cat("recorded n:", length(w), " median:", median(w), "\n")
cat("above 20.4:", sum(w > 20.4),
    " share %:", round(100 * mean(w > 20.4), 1), "\n")
cat("recon. mean:", round(mean(w), 2),
    " recon. max:", max(w), "\n")
wz <- ifelse(is.na(b$wait_minutes), 0, b$wait_minutes)
cat("zero-filled mean:", round(mean(wz), 2),
    " median:", median(wz), "\n")
cat("zero-filled share above 20.4 %:",
    round(100 * mean(wz > 20.4), 1), "\n")
