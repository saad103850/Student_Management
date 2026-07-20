from models.student import Student


class StudentService:

    def __init__(self):
        self.students = []

    def add_student(self, student: Student):
        """Add a student."""

        self.students.append(student)

        print("Student added successfully.")

    def view_students(self):
        """Display all students."""

        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display()
            print("-" * 30)

    def search_student(self, student_id):
        """Search student by ID."""

        for student in self.students:

            if student.student_id == student_id:
                return student

        return None

    def update_student(
        self,
        student_id,
        name,
        age,
        course,
        email,
    ):
        """Update student information."""

        student = self.search_student(student_id)

        if student:

            student.name = name
            student.age = age
            student.course = course
            student.email = email

            return True

        return False

    def delete_student(self, student_id):
        """Delete a student."""

        student = self.search_student(student_id)

        if student:

            self.students.remove(student)

            return True

        return False