# AI-generated code, checked by running (R 4.3.3). Run from the topic folder.
clubs <- read.csv("data/clubs_synthetic.csv", na.strings = c("NA", "-99"))
cat("rows read:", nrow(clubs), "\n")
cat("missing values:", sum(is.na(clubs)), "\n")
n <- nrow(clubs)
single <- c(A = sum(clubs$club_a), B = sum(clubs$club_b),
            C = sum(clubs$club_c))
pair <- c(AB = sum(clubs$club_a & clubs$club_b),
          AC = sum(clubs$club_a & clubs$club_c),
          BC = sum(clubs$club_b & clubs$club_c))
triple <- sum(clubs$club_a & clubs$club_b & clubs$club_c)
union <- sum(single) - sum(pair) + triple
direct <- sum(clubs$club_a | clubs$club_b | clubs$club_c)
cat("single counts:", single, "\n")
cat("pairwise counts:", pair, " triple:", triple, "\n")
cat("union (inclusion-exclusion):", union, "\n")
cat("union (direct row count):", direct, "\n")
cat("P(at least one club):", union / n, "\n")
cat("P(no club):", 1 - union / n, "\n")
cat("naive sum of singles / n:", sum(single) / n, "\n")
cat("union bounds: lower", max(single) / n,
    " upper", min(1, sum(single) / n), "\n")
