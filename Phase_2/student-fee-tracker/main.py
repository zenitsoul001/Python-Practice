import math


class Student:
    total_created = 0

    def __init__(self, student_id, name, tuition, scholarship=0):

        name = name.strip()

        if not name:
            raise ValueError("Student name cannot be empty.")

        if not math.isfinite(tuition) or not math.isfinite(scholarship):
            raise ValueError("Fee amounts must be finite numbers.")

        if tuition < 0:
            raise ValueError("Tuition fee cannot be negative.")

        if not 0 <= scholarship <= tuition:
            raise ValueError("Invalid scholarship amount.")


        if (
            not isinstance(student_id, int)
            or isinstance(student_id, bool)
            or student_id <= 0
        ):
            raise ValueError("Student ID must be a positive integer.")

        self.student_id = student_id

        self.name = name
        self.tuition = tuition
        self.scholarship = scholarship

        Student.total_created += 1

    def payable_fee(self):
        return self.tuition - self.scholarship


    def scholarship_percentage(self):
        if self.tuition == 0:
            return 0.0

        percentage = (self.scholarship / self.tuition) * 100
        return percentage

    def summary(self):
        return f"{self.name} : {self.payable_fee():,.2f}"

    def show_details(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Tuition: {self.tuition:,.2f}")
        print(f"Scholarship: {self.scholarship:,.2f}")
        print(f"Scholarship Percentage: {self.scholarship_percentage():.2f}%")
        print(f"Payable Fee: {self.payable_fee():,.2f}")

    @classmethod
    def from_dict(cls, data):
        return cls(
            student_id=int(data["student_id"]),
            name=data["name"],
            tuition=float(data["tuition"]),
            scholarship=float(data.get("scholarship", 0)),
        )


class InternationalStudent(Student):
    def __init__(
        self, student_id, name, tuition, scholarship=0, destination="Not specified"
    ):
        super().__init__(student_id, name, tuition, scholarship)
        self.destination = destination

    def summary(self):
        return (
            f"{super().summary()} | "
            f"Destination: {self.destination}"
        )


class FeeTracker:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        for existing_student in self.students:
            if existing_student.student_id == student.student_id:
                raise ValueError(
                    f"Student ID {student.student_id} already exists."
                )

        self.students.append(student)

    def show_students(self):
        if not self.students:
            print("No students to display.")
            return

        for student in self.students:
            print(student.summary())

    def search_students_by_name(self, name):
        name = name.strip().lower()
        return [student for student in self.students if student.name.lower() == name]

    def total_payable(self):
        return sum(student.payable_fee() for student in self.students)

class ResearchStudent(Student):
    def __init__(self, student_id, name, tuition, scholarship=0, research_topic="Not Mentioned"):
        super().__init__(student_id, name, tuition, scholarship)
        self.research_topic=research_topic

    def summary(self):
        return(
            f"{super().summary()} | "
            f"Research: {self.research_topic}"
        )

    def show_details(self):
        super().show_details()
        print(f"Research Topic: {self.research_topic}")


def main():
    tracker = FeeTracker()

    while True:
        print("\n--- STUDENT FEE TRACKER ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Total Payable Fees")
        print("4. Search Student by Name")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":

            try:
                student_id = int(input("Student ID: "))
                name = input("Student name: ")

                tuition = float(input("Tuition: "))
                scholarship = float(input("Scholarship: "))

                destination = input("Study Destination (optional): ").strip()

                if destination:
                    student = InternationalStudent(
                        student_id, name, tuition, scholarship, destination
                    )

                else:
                    student = Student(student_id, name, tuition, scholarship)

                tracker.add_student(student)
                print("Student added successfully.")

            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            tracker.show_students()

        elif choice == "3":
            print(f"Total Payable Fees: " f"{tracker.total_payable():,.2f}")

        elif choice == "4":
            name = input("Enter student name to search: ")
            students = tracker.search_students_by_name(name)
            if students:
                for student in students:
                    print(student.summary())
            else:
                print("Student not found.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    main()
