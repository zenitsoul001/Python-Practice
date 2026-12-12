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

# student = ResearchStudent(
#     104, "Priya", 25000, 5000, "Generative AI"
# )

# student.show_details()

# tracker = FeeTracker()

# student1 = Student(101, "Aman", 12000, 2000)
# student2 = Student(102, "Simran", 15000, 3000)

# tracker.add_student(student1)
# tracker.add_student(student2)

# tracker.save_to_csv("canada_students.csv")

# new_tracker = FeeTracker()

# new_tracker.load_from_csv("canada_students.csv")

# new_tracker.show_students()

from main import Student, FeeTracker

# new_tracker = FeeTracker()

# print("Before loading:", len(new_tracker.students))

# new_tracker.load_from_csv("canada_students.csv")

# print("After loading:", len(new_tracker.students))

# new_tracker.show_students()

# tracker = FeeTracker()
# tracker.load_from_csv("canada_students.csv")

# tracker = FeeTracker()
# tracker.load_from_csv("missing_students.csv")

# tracker = FeeTracker()
# tracker.load_from_csv("invalid_students.csv")

# tracker = FeeTracker()
# print("Before:", len(tracker.students))
# tracker.load_from_csv("partial_import_test.csv")
# print("After:", len(tracker.students))

# tracker = FeeTracker()

# tracker.add_student(Student(101, "Aman", 12000, 2000))
# tracker.add_student(Student(102, "Simran", 15000, 3000))

# tracker.save_to_json("canada_students.json")

new_tracker = FeeTracker()

# print("Before:", len(new_tracker.students))

# new_tracker.load_from_json("canada_students.json")

# print("After:", len(new_tracker.students))

# new_tracker.show_students()

# TEST 1: Valid JSON
# print("\n--- TEST 1: VALID JSON ---")

# tracker1 = FeeTracker()
# tracker1.load_from_json("canada_students.json")

# print("Students loaded:", len(tracker1.students))

# TEST 2: Missing JSON file
# print("\n--- TEST 2: MISSING FILE ---")

# tracker2 = FeeTracker()
# tracker2.load_from_json("missing_students.json")

# print("Students loaded:", len(tracker2.students))

# TEST 3: Invalid JSON syntax
# print("\n--- TEST 3: INVALID JSON ---")

# tracker3 = FeeTracker()
# tracker3.load_from_json("invalid_students.json")

# print("Students loaded:", len(tracker3.students))

# tracker4 = FeeTracker()
# tracker4.load_from_json("invalid_fee.json")

# tracker5 = FeeTracker()
# tracker5.load_from_json("missing_field.json")

tracker = FeeTracker()

print("Before:", len(tracker.students))

tracker.load_from_json("partial_import.json")

print("After:", len(tracker.students))