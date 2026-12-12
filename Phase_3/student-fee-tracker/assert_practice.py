from main import Student, FeeTracker

tracker = FeeTracker()

student1 = Student(101, "Aman", 12000, 2000)
student2 = Student(102, "Ravi", 15000, 3000)

tracker.add_student(student1)
tracker.add_student(student2)

#TODO 1: Assert that the tracker contains exactly 2 students
assert len(tracker.students) == 2, "Tracker should contain exactly 2 students."

# TODO 2: Assert that Aman's payable fee is 10000.
assert student1.payable_fee() == 10000, "Aman's payable fee should be 10000."

# Test 3: Assert that Ravi's scholarship percentage is 20.0.
assert student2.scholarship_percentage() == 20.0, "Ravi's scholarship percentage should be 20.0."

# TODO 4: Assert that the total payable fees equal 22000
assert tracker.total_payable() == 22000, "Total payable fees should be 22000."

# TODO 5: Assert that student1's student ID is 101.
assert student1.student_id == 101, "Student1's ID should be 101."

print("All assertion tests passed!")