# Figure data for Topic 6.6: running proportion, dice sum >= 10.
# Same seeded run quoted on the slides (random.Random(6606)).
import random

rng = random.Random(6606)
hits = 0
rows = []
for i in range(1, 2001):
    hits += rng.randint(1, 6) + rng.randint(1, 6) >= 10
    if i % 100 == 0:
        rows.append((i, hits / i))
with open("data/fig_running_proportion.csv", "w") as f:
    f.write("B,phat\n")
    for b, p in rows:
        f.write(f"{b},{p:.6f}\n")
print(rows)
