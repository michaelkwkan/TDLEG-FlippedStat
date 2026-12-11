# Feedback loop: iterate the stipulated squared-share rule (pandas)
import pandas as pd
df = pd.read_csv("data/feedback_loop_synthetic.csv")
print("rows:", len(df), "missing per column:")
print(df.isna().sum().to_string())
a = 0.60
print(f"round 0 attention share: {a:.4f}")
for t in range(1, 5):
    a = a**2 / (a**2 + (1 - a)**2)
    print(f"round {t} attention share: {a:.4f}")
print("matches shipped rounds:",
      round(a, 4) == round(df["attention_share"].iloc[-1], 4))
