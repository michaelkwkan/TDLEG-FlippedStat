d <- read.csv("data/shuttle_synthetic.csv")
no_off <- glm(count ~ rainy, family = poisson, data = d)
cat("no offset: exp(coef) =", round(exp(coef(no_off)[2]), 4),
    "(raw count ratio, the trap)\n")
d$trips <- d$trips_k * 1000
in_trips <- glm(count ~ rainy + offset(log(trips)),
                family = poisson, data = d)
cat("exposure in trips: intercept",
    round(coef(in_trips)[1], 4),
    "rate ratio", round(exp(coef(in_trips)[2]), 4), "\n")
fit <- glm(count ~ rainy + offset(log(trips_k)),
           family = poisson, data = d)
cat("expected incidents in 200k trips: dry",
    round(200 * exp(coef(fit)[1]), 1), "rainy",
    round(200 * exp(sum(coef(fit))), 1), "\n")
