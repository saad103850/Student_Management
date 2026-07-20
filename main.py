from models.student import Student
from services.student_service import StudentService
from storage.file_manager import load_students, save_students
from utils.logger import logger
from utils.validator import (
    validate_student_id,
    validate_student_name,
    validate_student_age,
    validate_student_course,
    validate_student_email,
)


def menu():
    """Display the main menu."""

    print("\n" + "=" * 40)
    print("      Student Management System")
    print("=" * 40)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Save Students")
    print("7. Exit")


def add_student(student_service):
    """Add a new student."""

    try:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        email = input("Enter Email: ")

        if not validate_student_id(student_id):
            logger.warning(f"Invalid Student ID: {student_id}")
            print("Invalid Student ID.")
            return

        if not validate_student_name(name):
            logger.warning("Invalid student name.")
            print("Invalid Name.")
            return

        if not validate_student_age(age):
            logger.warning(f"Invalid age: {age}")
            print("Invalid Age.")
            return

        if not validate_student_course(course):
            logger.warning(f"Invalid course: {course}")
            print("Invalid Course.")
            return

        if not validate_student_email(email):
            logger.warning(f"Invalid email: {email}")
            print("Invalid Email.")
            return

        student = Student(
            student_id,
            name,
            age,
            course,
            email,
        )

        if student_service.add_student(student):

            save_students(student_service.students)

            logger.info(
                f"Student Added -> ID:{student.student_id}, Name:{student.name}"
            )

            print("\nStudent added successfully!")

        else:

            logger.warning(f"Duplicate Student ID: {student.student_id}")
            print("Student ID already exists.")

    except ValueError:

        logger.error("Student ID or Age must be integers.")

        print("Student ID and Age must be numbers.")


def view_students(student_service):
    """Display all students."""

    logger.info("Viewed all students.")

    student_service.view_students()


def search_student(student_service):
    """Search for a student by ID."""

    try:

        student_id = int(input("Enter Student ID to search: "))

        student = student_service.search_student(student_id)

        if student:

            logger.info(f"Student searched -> ID:{student_id}")

            print("\nStudent Found\n")

            student.display()

        else:

            logger.warning(f"Student ID {student_id} not found.")

            print("Student not found.")

    except ValueError:

        logger.error("Invalid Student ID while searching.")

        print("Please enter a valid Student ID.")


def update_student(student_service):
    """Update an existing student."""

    try:

        student_id = int(input("Enter Student ID to update: "))

        student = student_service.search_student(student_id)

        if not student:

            logger.warning(f"Student ID {student_id} not found.")

            print("Student not found.")

            return

        print("\nLeave any field empty to keep its current value.\n")

        name = input(f"Name [{student.name}]: ").strip() or student.name

        age = input(f"Age [{student.age}]: ").strip()

        if age == "":
            age = student.age
        else:
            age = int(age)

        course = (
            input(f"Course [{student.course}]: ").strip()
            or student.course
        )

        email = (
            input(f"Email [{student.email}]: ").strip()
            or student.email
        )

        if not validate_student_name(name):
            logger.warning("Invalid student name while updating.")
            print("Invalid Name.")
            return

        if not validate_student_age(age):
            logger.warning(f"Invalid age while updating: {age}")
            print("Invalid Age.")
            return

        if not validate_student_course(course):
            logger.warning(f"Invalid course while updating: {course}")
            print("Invalid Course.")
            return

        if not validate_student_email(email):
            logger.warning(f"Invalid email while updating: {email}")
            print("Invalid Email.")
            return

        if student_service.update_student(
            student_id,
            name,
            age,
            course,
            email,
        ):

            save_students(student_service.students)

            logger.info(f"Student Updated -> ID:{student_id}")

            print("Student updated successfully.")

        else:

            logger.error(f"Failed to update student ID {student_id}")

            print("Update failed.")

    except ValueError:

        logger.error("Invalid numeric value entered while updating.")

        print("Student ID and Age must be valid numbers.")


def delete_student(student_service):
    """Delete a student."""

    try:

        student_id = int(input("Enter Student ID to delete: "))

        if student_service.delete_student(student_id):

            save_students(student_service.students)

            logger.info(f"Student Deleted -> ID:{student_id}")

            print("Student deleted successfully.")

        else:

            logger.warning(f"Student ID {student_id} not found.")

            print("Student not found.")

    except ValueError:

        logger.error("Invalid Student ID while deleting.")

        print("Please enter a valid Student ID.")


def save_data(student_service):
    """Save students to the JSON file."""

    save_students(student_service.students)

    logger.info("Student data saved.")

    print("Students saved successfully.")


def main():
    """Run the Student Management System."""

    student_service = StudentService()

    student_service.students = load_students()

    logger.info("Application Started")

    while True:

        menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student(student_service)

        elif choice == "2":
            view_students(student_service)

        elif choice == "3":
            search_student(student_service)

        elif choice == "4":
            update_student(student_service)

        elif choice == "5":
            delete_student(student_service)

        elif choice == "6":
            save_data(student_service)

        elif choice == "7":

            logger.info("Application Closed")

            print("\nThank you for using Student Management System.")
            print("Goodbye!")

            break

        else:

            logger.warning(f"Invalid menu choice: {choice}")

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()