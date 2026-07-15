from models.student import Student


class StudentService:

    def __init__(self):
        self.students = []

    def add_student(self, student: Student):
        self.students.append(student)
        print("Student added successfully.")

    def view_students(self):

        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display()
            print("-" * 30)

    def search_student(self, student_id):

        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def delete_student(self, student_id):

        student = self.search_student(student_id)

        if student:
            self.students.remove(student)
            return True
        return False