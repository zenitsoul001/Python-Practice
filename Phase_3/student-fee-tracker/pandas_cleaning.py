import pandas as pd

df = pd.read_csv("messy_students.csv")

#TODO 1: Display original values
print("Original Data:")
print(df)

#TODO 2: Count missing values
print("\nMissing Values:")
print(df.isna().sum())

# TODO 3: Replace missing values in scholarship with 0
df["scholarship"] = df["scholarship"].fillna(0).astype(int)

# TODO 4: Create a new column named payable_fee by subtracting scholarship from tuition
df["payable_fee"] = df["tuition"] - df["scholarship"]

# TODO 5: Display the cleaned dataframe
print("\n Cleaned Data:")
print(df)
# To display all columns without truncation
print(df.to_string(index=False))