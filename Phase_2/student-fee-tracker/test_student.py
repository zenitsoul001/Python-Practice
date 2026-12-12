from main import Student, InternationalStudent, FeeTracker, ResearchStudent

# # Test 1: Basic student
# student1 = Student(101, "Aman", 20000, 5000)

# assert student1.payable_fee() == 15000
# assert student1.scholarship_percentage() == 25.0

# # Test 2: Zero tuition
# student2 = Student(102, "Rahul", 0, 0)
# assert student2.scholarship_percentage() == 0.0

# # Test 3: Inheritance
# student3 = InternationalStudent(
#     103, "Simran", 15000, 3000, "Canada"
# )

# assert student3.payable_fee() == 12000
# assert student3.destination == "Canada"

# # Test 4: Duplicate IDs
# tracker = FeeTracker()
# tracker.add_student(student1)

# try:
#     tracker.add_student(Student(101, "Other", 10000))
# except ValueError:
#     print("Duplicate ID correctly rejected.")
# else:
#     raise AssertionError("Duplicate ID was accepted!")

# # Test 5: Search
# results = tracker.search_students_by_name("AMAN")
# assert len(results) == 1
# assert results[0].student_id == 101

# print("All tests passed!")

# student = ResearchStudent(
#     104, "Priya", 25000, 5000, "Generative AI"
# )

# print(student.summary())
# print(student.payable_fee())
# print(student.scholarship_percentage())

student = ResearchStudent(
    104, "Priya", 25000, 5000, "Generative AI"
)

student.show_details()