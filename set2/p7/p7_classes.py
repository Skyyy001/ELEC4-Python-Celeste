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

    # Update the student's name and grade.
    def update_information(self, full_name, grade):
        if not full_name.strip():
            print("Student name cannot be empty.")
            return False

        if self.set_grade(grade):
            self.full_name = full_name.strip()
            print("Student information updated successfully!")
            return True

        return False
    
    # Display student information.
    def display_information(self):
        print("------------------------------")
        print("Student ID:", self.student_id)
        print("Full Name:", self.full_name)
        print("Subject:", self.subject.subject_name)
        print(f"Grade: {self.get_grade():.2f}")


# Represents a school section containing students.
class Section:

    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # Add a student object to the section.
    def add_student(self, student):
        self.students.append(student)

    # Display all students belonging to the section.
    def display_students(self):
        print("\n===== SECTION INFORMATION =====")
        print("Section:", self.section_name)
        print("Total Students:", len(self.students))

        for student in self.students:
            student.display_information()

# Demonstrate the interaction between the three classes.
def main():
    print("====================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("====================================")
    print("Student: Antonio Caracas Celeste")
    print("Section: IV-BSIT-A")

    # Create a subject object.
    subject = Subject("ELEC4", "Python Programming")

    # Create three student objects.
    student1 = Student(
        "2026-001", "Julian Sterling", subject, 95
    )

    student2 = Student(
        "2026-002", "Dominic Moretti", subject, 89
    )

    student3 = Student(
        "2026-003", "Ethan Vance", subject, 90
    )

    # Create a section and add the student objects.
    section = Section("IV-BSIT-D")

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("\n===== SUBJECT INFORMATION =====")
    subject.display_information()

    print("\n===== ORIGINAL STUDENT RECORDS =====")
    section.display_students()

    # Test invalid grade modification.
    print("\n===== INVALID GRADE TEST =====")
    print("Current grade:", student1.get_grade())

    student1.set_grade(105)

    print("Grade after invalid update:", student1.get_grade())

    # Update one student's information.
    print("\n===== UPDATE STUDENT INFORMATION =====")

    student1.update_information("Julian Sterling", 98)

    print("New grade:", student1.get_grade())

    # Display all students after the update.
    print("\n===== UPDATED STUDENT RECORDS =====")
    section.display_students()


if __name__ == "__main__":
    main()