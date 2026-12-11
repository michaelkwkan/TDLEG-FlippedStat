# AI-generated code, checked by running. Run from the topic folder.
cat(R.version.string, "\n")
hours <- read.csv("data/course_hours.csv")
week1 <- read.csv("data/week1_topics.csv")
spec <- read.csv("data/spec_hours.csv")
cat("course_hours rows:", nrow(hours),
    "missing hours:", sum(is.na(hours$hours)), "\n")
cat("week1_topics rows:", nrow(week1),
    "missing hours:", sum(is.na(week1$hours)), "\n")
cat("spec_hours rows:", nrow(spec),
    "missing hours:", sum(is.na(spec$hours)), "\n")
core <- sum(hours$hours[hours$group == "core"])
elec <- sort(hours$hours[hours$group == "elective"])
cat(sprintf("content-derived core total (h): %.2f\n", core))
cat(sprintf("week 1 total (h): %.2f\n", sum(week1$hours)))
cat(sprintf("content-derived electives total (h): %.2f\n", sum(elec)))
cat(sprintf("content-derived endorsement recomputed range (h): %.2f to %.2f\n",
            core + sum(elec[1:2]), core + sum(elec[3:4])))
cat("content-derived stated endorsement range (h): 134.99 to 137.82\n")
cat(sprintf("content-derived distinction total (h): %.2f\n", core + sum(elec)))
spec_core <- sum(spec$hours[spec$group == "core"])
spec_elec <- sort(spec$hours[spec$group == "elective"])
cat(sprintf("spec-basis core total (h): %.2f\n", spec_core))
cat(sprintf("spec-basis endorsement recomputed range (h): %.2f to %.2f\n",
            spec_core + sum(spec_elec[1:2]),
            spec_core + sum(spec_elec[3:4])))
cat("spec-basis endorsement originally stated (h): 131 to 133.75\n")
cat("spec-basis endorsement corrected range (h): 130.00 to 133.75\n")
cat(sprintf("core at 8 h/week (weeks): %.3f\n", core / 8))
