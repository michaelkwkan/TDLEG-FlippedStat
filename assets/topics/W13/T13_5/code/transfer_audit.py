# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4).
import pandas as pd

df = pd.read_csv("data/workshop_transfer_synthetic.csv")
print("rows_raw:", len(df))
print("duplicate_rows:", int(df.duplicated(subset="id").sum()))
df = df.drop_duplicates(subset="id")
print("participants_after_dedup:", len(df))
print("missing_rating:", int(df["rating"].isna().sum()))
print("missing_minutes:", int(df["minutes"].isna().sum()))
print("missing_both:", int((df["rating"].isna()
                            & df["minutes"].isna()).sum()))
complete = int((df["rating"].notna() & df["minutes"].notna()).sum())
print(f"complete_cases: {complete} ({100 * complete / len(df):.1f}%)")
print(f"mean_rating_default_pandas_skipna: {df['rating'].mean():.4f} "
      f"over {int(df['rating'].count())} observed")
print(f"mean_rating_skipna_False: {df['rating'].mean(skipna=False)}")
