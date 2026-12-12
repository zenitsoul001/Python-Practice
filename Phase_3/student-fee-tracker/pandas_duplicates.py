import pandas as pd

df = pd.read_csv("duplicate_students.csv")

#TODO 1: Display original records
print("Original Records")
print(df)

#TODO 2: Count duplicate student IDs
duplicate_count = df.duplicated(subset=["student_id"]).sum()
print("\nDuplicate ID count:", duplicate_count)

#TODO 3: Remove duplicate IDs
df = df.drop_duplicates(subset=["student_id"], keep="first").reset_index(drop=True) #reset the index so after dropping the indexes are in order

#TODO 4: Remove extra spaces from names
df["name"] = df["name"].str.strip()

#TODO 5: Fill missing scholarships with 0
df["scholarship"] = df["scholarship"].fillna(0).astype(int)

#TODO 6: Calculate payable_fee
df["payable_fee"] = df["tuition"] - df["scholarship"]

#TODO 7: Display cleaned records
print("\nCleaned Records")
print(df)

#TODO 8: Export data to clean_students.csv
df.to_csv("clean_students.csv", index=False, encoding="utf-8")

clean_df = pd.read_csv("clean_students.csv")

assert len(clean_df) == 4
assert clean_df["student_id"].is_unique
assert clean_df["scholarship"].isna().sum() == 0
assert clean_df["payable_fee"].sum() == 56000

print("All data validation tests passed!")