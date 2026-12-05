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


# Demonstrate inheritance and polymorphism.
def main():
    print("====================================")
    print("    INHERITANCE AND POLYMORPHISM")
    print("====================================")
    print("Student: Antonio Caracas Celeste")
    print("Section: IV-BSIT-A")

    # Create objects from different classes.
    person = Person("Sophia Romano", 25)

    student1 = Student(
        "Julian Sterling", 21, "2026-001", "IV-BSIT-D"
    )

    student2 = Student(
        "Dominic Moretti", 22, "2026-002", "IV-BSIT-D"
    )

    teacher = Teacher(
        "Damian Cross", 35, "EMP-001", "Python Programming"
    )

    # Verify inheritance.
    print("\n===== INHERITANCE VERIFICATION =====")
    print("Student inherits Person:", isinstance(student1, Person))
    print("Teacher inherits Person:", isinstance(teacher, Person))

    # Store different objects in one list.
    people = [person, student1, student2, teacher]

    # Demonstrate polymorphism using the same method.
    print("\n===== POLYMORPHISM DEMONSTRATION =====")

    for individual in people:
        print("------------------------------")
        print("Object Type:", type(individual).__name__)
        individual.introduce()

    print("------------------------------")
    print("Total Objects:", len(people))
    print("Demonstration completed successfully!")


if __name__ == "__main__":
    main()


# Inheritance is demonstrated by the Student and Teacher classes, which inherit the common attributes 
# from the Person class, while both child classes use super().__init__() to initialize the inherited 
# name and age attributes. Method overriding allows each child class to provide its own implementation 
# of the introduce() method. Polymorphism is demonstrated by calling introduce() on different objects 
# in the same list and producing different outputs.