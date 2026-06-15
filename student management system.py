class Student:
    def __init__(self, student_id, name, age, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.marks}")
        print("-" * 30)


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        student = Student(student_id, name, age, marks)
        self.students.append(student)

        print("Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found!")
            return

        print("\n===== STUDENT RECORDS =====")
        for student in self.students:
            student.display()

    def search_student(self):
        student_id = input("Enter Student ID to Search: ")

        for student in self.students:
            if student.student_id == student_id:
                print("\nStudent Found:")
                student.display()
                return

        print("Student not found!")

    def update_marks(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                new_marks = float(input("Enter New Marks: "))
                student.marks = new_marks
                print("Marks Updated Successfully!")
                return

        print("Student not found!")

    def delete_student(self):
        student_id = input("Enter Student ID to Delete: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student Deleted Successfully!")
                return

        print("Student not found!")

    def highest_marks_student(self):
        if not self.students:
            print("No student records available!")
            return

        topper = max(self.students, key=lambda student: student.marks)

        print("\n===== TOPPER DETAILS =====")
        topper.display()


def main():
    sms = StudentManagementSystem()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Highest Marks Student")
        print("7. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            sms.add_student()

        elif choice == "2":
            sms.view_students()

        elif choice == "3":
            sms.search_student()

        elif choice == "4":
            sms.update_marks()

        elif choice == "5":
            sms.delete_student()

        elif choice == "6":
            sms.highest_marks_student()

        elif choice == "7":
            print("Thank You for Using Student Management System!")
            break

        else:
            print("Invalid Choice! Try Again.")


main()