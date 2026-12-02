# Full Name: Antonio Caracas Celeste
# Section: IV-BSIT-A
# Activity: P5 - Student Information File System
# Date: December 2, 2026

from pathlib import Path

FILE_NAME = Path(__file__).with_name("students.txt")


# Load existing student records from the text file.
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                record = line.strip().split("|")

                if len(record) == 4:
                    students.append(record)

    except FileNotFoundError:
        print("No existing student records.")

    return students


# Accept and validate the student's general average.
def get_average():
    while True:
        try:
            average = float(input("Enter general average: "))

            if 0 <= average <= 100:
                return average

            print("Average must be from 0 to 100.")

        except ValueError:
            print("Please enter a valid number.")


# Add a new student and append the record to the file.
def add_student(students):
    student_id = input("Enter student ID: ").strip()

    for student in students:
        if student[0] == student_id:
            print("Student ID already exists.")
            return

    full_name = input("Enter full name: ").strip()
    section = input("Enter course/section: ").strip()

    if not student_id or not full_name or not section:
        print("All fields are required.")
        return

    if any("|" in field for field in
           [student_id, full_name, section]):
        print("The | character is not allowed.")
        return

    average = get_average()

    record = [
        student_id,
        full_name,
        section,
        f"{average:.2f}"
    ]

    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write("|".join(record) + "\n")

    students.append(record)

    print("Student record saved successfully!")


# Display all student records.
def display_students(students):
    if not students:
        print("No student records available.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print("------------------------------")
        print("Student ID:", student[0])
        print("Full Name:", student[1])
        print("Course/Section:", student[2])
        print("General Average:", student[3])

    print("------------------------------")
    print("Total Students:", len(students))


# Main menu of the program.
def main():
    students = load_students()

    print("================================")
    print(" STUDENT INFORMATION FILE SYSTEM")
    print("================================")
    print("Student: Antonio Caracas Celeste")
    print("Section: IV-BSIT-A")

    while True:
        print("\n===== MAIN MENU =====")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()