# ELEC 4 - Python Programming

**Student:** Antonio Caracas Celeste  
**Section:** IV-BSIT-A  
**Course:** ELEC 4 - Elective 4

## Set 1 Activities

| Activity | Description | Folder |
| --- | --- | --- |
| P1 | Student Grade Calculator | [View Activity](set1/p1/) |
| P2 | Custom Module: student_utils | [View Activity](set1/p2/) |
| P3 | Student Record Manager | [View Activity](set1/p3/) |
| P4 | Safe Menu Program | [View Activity](set1/p4/) |

### P1 - Student Grade Calculator

A menu-driven Python program that accepts and validates
student grades, calculates the average, identifies the
highest and lowest grades, and determines the pass or
fail status.

**How to run:**

python set1/p1/p1_grade_calculator.py

**Program Output:**

![P1 Program Output](set1/p1/screenshots/P1_02_Passed_Results.png)


### P2 - Custom Module: student_utils

A modular Python program that uses reusable functions
to calculate the average, highest and lowest grades,
and determine the pass or fail status. It demonstrates
two import styles and uses the datetime module to
display the report generation date and time.

**Source Files:**

- student_utils.py - Contains reusable grade calculation functions.
- p2_main.py - Handles user input and displays the grade report.

**How to run:**

python set1/p2/p2_main.py

**Program Output:**

![P2 Program Output](set1/p2/screenshots/P2_01_Program_Output.png)

**Input Validation and Failed Results:**

![P2 Validation](set1/p2/screenshots/P2_02_Validation_and_Failed.png)

### P3 - Student Record Manager

A menu-driven Python program that manages student
names using lists and sets. It allows users to add,
remove, search, and display student records while
preventing duplicate entries.

**Features:**

- Add and remove student records.
- Case-insensitive duplicate prevention.
- Partial-name searching.
- Alphabetical display with numbering and total count.

***How to run:**

python set1/p3/p3_record_manager.py

**Adding Students:**

![Add Students](set1/p3/screenshots/P3_01_Add_Students.png)

**Duplicate Prevention:**

![Duplicate Prevention](set1/p3/screenshots/P3_02_Duplicate_Prevention.png)

**Display All Students:**

![Display Students](set1/p3/screenshots/P3_03_Display_Students.png)

**Search Student:**

![Search Student](set1/p3/screenshots/P3_04_Search_Student.png)

**Remove Student:**

![Remove Student](set1/p3/screenshots/P3_05_Remove_Student.png)

### P4 - Safe Menu Program

A menu-driven Python program that demonstrates
exception handling through division and file reading
operations. It handles invalid inputs and common
errors without interrupting the program.

**Features:**

- Division of two user-entered numbers.
- Invalid numeric input handling (ValueError).
- Division by zero handling (ZeroDivisionError).
- File reading and missing file handling (FileNotFoundError).
- Invalid menu selection handling.
- Demonstrates try, except, else, and finally.

**How to run:**

python set1/p4/p4_exceptions.py

For successful file reading, select option 2 and enter
set1/p4/sample.txt when running from the repository root.

**Invalid Numeric Input:**

![Invalid Number](set1/p4/screenshots/P4_01_Invalid_Number.png)

***Division by Zero:**

![Division by Zero](set1/p4/screenshots/P4_02_Division_By_Zero.png)

**File Not Found:**

![File Not Found](set1/p4/screenshots/P4_03_File_Not_Found.png)

***Invalid Menu Selection:**

![Invalid Menu](set1/p4/screenshots/P4_04_Invalid_Menu.png)

**Successful File Reading:**

![File Reading](set1/p4/screenshots/P4_05_Successful_File_Reading.png)

**Successful Division:**

![Successful Division](set1/p4/screenshots/P4_06_Successful_Division.png)


## Set 2 Activities

| Activity | Description | Folder |
| --- | --- | --- |
| P5 | Student Information File System | [View Activity](set2/p5/) |
| P6 | Recursion Toolkit | [View Activity](set2/p6/) |
| P7 | Student Management System with Classes | [View Activity](set2/p7/) |
| P8 | Inheritance and Polymorphism | [View Activity](set2/p8/) |

## P5 - Student Information File System

A menu-driven Python program that manages student records
using text file input and output.

### Features

- Add student records
- Display all student records
- Search students by ID
- Update student information
- Prevent duplicate student IDs
- Validate general average input
- Automatically load saved records
- Permanently save records in students.txt

### Concepts Applied

- File reading, writing, and appending
- Exception handling
- Functions and lists
- Input validation
- with open() statements

### How to Run

Run the following command from the repository root:

    python set2/p5/p5_file_system.py

### Program Output

![Saved Student Records](set2/p5/screenshots/P5_01_Records_Saved.png)

![Reopened Student Records](set2/p5/screenshots/P5_03_Reopened_Records.png)

![Update Student Information](set2/p5/screenshots/P5_05_Update_Student.png)

## P6 - Recursion Toolkit

A menu-driven Python program demonstrating recursive
functions, base cases, and recursive calls.

### Features

- Recursive factorial calculation
- Recursive Fibonacci calculation and sequence generation
- Recursive summation of numbers
- Recursive searching in a list
- Interactive menu
- Input validation and recursion limits

### Concepts Applied

- Recursion
- Base cases
- Recursive calls
- Functions and return values
- Lists
- Exception handling

The four recursive functions do not use loops internally.
Fibonacci indexing starts at F(0) = 0 and F(1) = 1.

### How to Run

    python set2/p6/p6_recursion.py

### Program Output

![Factorial](set2/p6/screenshots/P6_02_Factorial.png)

![Fibonacci](set2/p6/screenshots/P6_03_Fibonacci.png)

![Sum of Numbers](set2/p6/screenshots/P6_04_Sum_Numbers.png)

![Recursive Search](set2/p6/screenshots/P6_05_Search_Found.png)

## P7 - Student Management System with Classes

A Python program demonstrating object-oriented programming
through a simple school management system.

### Features

- Student information management
- Subject information management
- Section-based student organization
- Private grade attribute
- Getter and setter methods
- Grade validation
- Student information updates
- Display of multiple student objects

### Concepts Applied

- Object-oriented programming
- Classes and objects
- Constructors and instance attributes
- Methods
- Encapsulation
- Private attributes
- Object composition

### Classes Used

| Class | Description |
| --- | --- |
| Student | Manages student information and grades |
| Subject | Stores subject information |
| Section | Organizes and displays student objects |

### How to Run

    python set2/p7/p7_classes.py

### Program Output

![Original Records](set2/p7/screenshots/P7_02_Original_Records.png)

![Invalid Grade Validation](set2/p7/screenshots/P7_03_Invalid_Grade.png)

![Student Update](set2/p7/screenshots/P7_04_Update_Student.png)

![Updated Records](set2/p7/screenshots/P7_05_Updated_Records.png)

## P8 - Inheritance and Polymorphism

A Python program demonstrating inheritance, method overriding,
and polymorphism using a simple school-based class hierarchy.

### Features

- Parent class with common attributes
- Student and Teacher child classes
- Parent initialization using super()
- Method overriding
- Inheritance verification
- Polymorphism using a list of different objects

### Concepts Applied

- Object-oriented programming
- Parent and child classes
- Inheritance
- Polymorphism
- Method overriding
- super() function

### Classes Used

| Class | Description |
| --- | --- |
| Person | Parent class containing name and age |
| Student | Child class containing student ID and section |
| Teacher | Child class containing employee ID and subject |

### How to Run

    python set2/p8/p8_inheritance.py

### Program Output

![Inheritance Testing](set2/p8/screenshots/P8_01_Inheritance_Testing.png)

![Inheritance Verification](set2/p8/screenshots/P8_02_Inheritance_Verification.png)

![Polymorphism Demonstration](set2/p8/screenshots/P8_03_Polymorphism_Demonstration.png)

![Code Explanation](set2/p8/screenshots/P8_04_Code_Explanation.png)