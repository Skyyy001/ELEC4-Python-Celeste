# Full Name: Antonio Caracas Celeste
# Section: IV-BSIT-A
# Activity: P8 - Inheritance and Polymorphism
# Date: December 5, 2026


# Parent class containing common attributes.
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")


# Child class inheriting from Person.
class Student(Person):

    def __init__(self, name, age, student_id, section):
        super().__init__(name, age)
        self.student_id = student_id
        self.section = section

    # Override the introduce method.
    def introduce(self):
        print(f"Hello! I am {self.name}, a student.")
        print(f"Age: {self.age}")
        print(f"Student ID: {self.student_id}")
        print(f"Section: {self.section}")


# Child class inheriting from Person.
class Teacher(Person):

    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    # Override the introduce method.
    def introduce(self):
        print(f"Hello! I am {self.name}, a teacher.")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Subject: {self.subject}")


# Initial testing of inheritance and method overriding.
if __name__ == "__main__":

    print("====================================")
    print("    INHERITANCE AND POLYMORPHISM")
    print("====================================")
    print("Student: Antonio Caracas Celeste")
    print("Section: IV-BSIT-A")

    person = Person("Sophia Romano", 25)

    student = Student(
        "Julian Sterling", 21, "2026-001", "IV-BSIT-D"
    )

    teacher = Teacher(
        "Damian Cross", 35, "EMP-001", "Python Programming"
    )

    print("\n===== PARENT CLASS =====")
    person.introduce()

    print("\n===== STUDENT CLASS =====")
    student.introduce()

    print("\n===== TEACHER CLASS =====")
    teacher.introduce()

    print("\n===== INHERITANCE VERIFICATION =====")
    print("Student inherits Person:", isinstance(student, Person))
    print("Teacher inherits Person:", isinstance(teacher, Person))