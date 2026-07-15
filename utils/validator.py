

def validate_student_id(student_id :int):
    return student_id >= 0

def validate_student_name(name :str):
    return len(name.strip()) >= 3

def validate_student_age(age :int):
    return 5 <= age <= 50

def validate_student_course(course :str):
    return len(course.strip()) >= 2

def validate_student_email(email):
    return "@" in email and "." in email 



