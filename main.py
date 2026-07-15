from services.student_service import StudentService
from storage.file_manager import save_students, load_students
from models.student import Student
from utils.validator import (
    validate_student_id, 
    validate_student_name, 
    validate_student_age, 
    validate_student_course,
      validate_student_email 
)                             


student_services = StudentService()

student_services.students = load_students()

while True:

    print("\n" + "=" * 40)
    print(" Student Management System ")
    print("=" * 40)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Save Students")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:

            student_id = int(input("Enter Student ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            course = input("Enter Course: ")
            email = input("Enter Email: ")

            if not validate_student_id(student_id):
                print("Invalid Student ID.")
                continue

            if not validate_student_name(name):
                print("Invalid Name.")
                continue

            if not validate_student_age(age):
                print("Invalid Age.")
                continue

            if not validate_student_email(email):
                print("Invalid Email.")
                continue

            student = Student(
                student_id,
                name,
                age,
                course,
                email
            )

            student_services.add_student(student)

            save_students(student_services.students)

            print("Student added successfully!")

        except ValueError:
            print("Please enter numbers for Student ID and Age.")

    elif choice == "2":
        student_services.view_students()

    elif choice == "3":
         try:
            student_id = int(input("Enter Student ID to search: "))

            student = student_services.search_student(student_id)

            if student:
                print("\nStudent Found\n")
                student.display()
            else:
                print("Student not found.")

         except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":
        try:
            student_id = int(input("Enter Student ID to delete: "))

            if student_services.delete_student(student_id):
                save_students(student_services.students)
                print("Student deleted successfully.")
            else:
                print("Student not found.")


        except ValueError:
             print("Please enter a valid number.")

    elif choice == "5":
        save_students(student_services.students)

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

