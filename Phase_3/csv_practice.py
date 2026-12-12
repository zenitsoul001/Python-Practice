# import csv

# students = [
#     [101, "Aman", 12000, 2000],
#     [102, "Simran", 15000, 3000],
#     [103, "Rahul", 20000, 5000]
# ]

# with open("students.csv", "w", newline="", encoding="utf-8") as file:

#     writer = csv.writer(file)

#     writer.writerow([
#         "student_id",
#         "name",
#         "tuition",
#         "scholarship"
#     ])

#     writer.writerows(students)

# print("Student data saved successfully!")

import csv

students = [
    {
        "student_id": 101,
        "name": "Aman",
        "tuition": 12000,
        "scholarship": 2000
    },
    {
        "student_id": 102,
        "name": "Simran",
        "tuition": 15000,
        "scholarship": 3000
    },
    {
        "student_id": 103,
        "name": "Rohit",
        "tuition": 20000,
        "scholarship": 2000
    }
]

fieldnames = [
    "student_id",
    "name",
    "tuition",
    "scholarship"
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    writer.writerows(students)

print("Students exported successfully!")