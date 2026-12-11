# AI-generated code, checked by running. Run from the topic folder.
cat(R.version.string, "\n")
hours <- read.csv("data/course_hours.csv")
week1 <- read.csv("data/week1_topics.csv")
cat("course_hours rows:", nrow(hours),
    " missing hours:", sum(is.na(hours$hours)), "\n")
cat("week1_topics rows:", nrow(week1),
    " missing hours:", sum(is.na(week1$hours)), "\n")
core <- sum(hours$hours[hours$group == "core"])
elec <- sort(hours$hours[hours$group == "elective"])
cat(sprintf("core total (h): %.2f\n", core))
cat(sprintf("week 1 total (h): %.2f\n", sum(week1$hours)))
cat(sprintf("electives total (h): %.2f\n", sum(elec)))
cat(sprintf("endorsement recomputed range (h): %.2f to %.2f\n",
            core + sum(elec[1:2]), core + sum(elec[3:4])))
cat("stated endorsement range (h): 134.99 to 137.82\n")
cat(sprintf("distinction total (h): %.2f\n", core + sum(elec)))
cat(sprintf("core at 8 h/week (weeks): %.3f\n", core / 8))
