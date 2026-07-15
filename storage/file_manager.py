import json
from models.student import Student


def save_students(students):
    """
    Save a list of Student objects to a JSON file.
    """

    data = []

    for student in students:
        data.append(student.to_dict())

    with open("data/students.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Students saved successfully.")


def load_students():
    """
    Load students from the JSON file and return
    them as a list of Student objects.
    """

    try:
        with open("data/students.json", "r") as file:

            data = json.load(file)

            students = []

            for item in data:

                student = Student(
                    item["student_id"],
                    item["name"],
                    item["age"],
                    item["course"],
                    item["email"]
                )

                students.append(student)

            return students

    except FileNotFoundError:
        print("No saved student file found.")
        return []