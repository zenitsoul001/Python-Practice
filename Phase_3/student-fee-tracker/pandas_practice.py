import pandas as pd

df = pd.read_csv("canada_students.csv")

# All student records
print(df)

# The total number of students
print("Total number of students:", len(df))

# The names of all students
print("Names of all students:", df["name"].tolist())

# Students whose tuition fee is greater than 15,000
filtered_students_by_fee = df[df["tuition"] >= 15000]
print("Students having tuition fee greater than or equal to 15,000:", filtered_students_by_fee)

# The average tuition fee.
print("Average tuition fee:", df["tuition"].mean())