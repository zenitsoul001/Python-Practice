import json

student = {
    "student_id": 101,
    "name": "Aman",
    "tuition": 12000,
    "scholarship": 2000
}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

print("Student saved successfully!")

with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print(loaded_student["name"])
print(loaded_student["tuition"])