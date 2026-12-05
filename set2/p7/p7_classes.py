# Full Name: Antonio Caracas Celeste
# Section: IV-BSIT-A
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026


# Represents a school subject.
class Subject:

    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_information(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)


# Represents a student and the student's grade.
class Student:

    def __init__(self, student_id, full_name, subject, grade):
        self.student_id = student_id
        self.full_name = full_name
        self.subject = subject
        self.__grade = 0

        self.set_grade(grade)

    # Getter method for the private grade attribute.
    def get_grade(self):
        return self.__grade

    # Setter method with grade validation.
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade. Grade must be from 0 to 100.")
        return False

    # Display student information.
    def display_information(self):
        print("------------------------------")
        print("Student ID:", self.student_id)
        print("Full Name:", self.full_name)
        print("Subject:", self.subject.subject_name)
        print(f"Grade: {self.get_grade():.2f}")


# Initial testing of the classes.
if __name__ == "__main__":

    print("====================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("====================================")
    print("Student: Antonio Caracas Celeste")
    print("Section: IV-BSIT-A")

    subject = Subject("ELEC4", "Python Programming")

    student1 = Student(
        "2026-001", "Julian Sterling", subject, 95
    )

    print("\n===== SUBJECT INFORMATION =====")
    subject.display_information()

    print("\n===== STUDENT INFORMATION =====")
    student1.display_information()

    print("\n===== PRIVATE ATTRIBUTE TEST =====")
    print("Current grade:", student1.get_grade())

    print("\n===== INVALID GRADE TEST =====")
    student1.set_grade(105)
    print("Grade after invalid update:", student1.get_grade())

    print("\n===== VALID GRADE TEST =====")
    student1.set_grade(97)
    print("Updated grade:", student1.get_grade())