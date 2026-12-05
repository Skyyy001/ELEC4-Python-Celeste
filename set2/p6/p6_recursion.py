# Full Name: Antonio Caracas Celeste
# Section: IV-BSIT-A
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026


# Base case: When n is 0 or 1, return 1.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Base case: When n is 0 or 1, return n.
# Recursive calls: fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 0 or n == 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: When n is 0, return 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base cases: Empty list or matching first item.
# Recursive call: search(items[1:], target).
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)

# Accept and validate a non-negative integer.
def get_number(prompt, maximum):
    while True:
        try:
            number = int(input(prompt))

            if 0 <= number <= maximum:
                return number

            print(f"Enter a number from 0 to {maximum}.")

        except ValueError:
            print("Please enter a valid whole number.")


# Accept a list of integers for recursive searching.
def get_items():
    while True:
        try:
            values = input("Enter numbers separated by spaces: ")
            items = [int(value) for value in values.split()]

            if 1 <= len(items) <= 100:
                return items

            print("Enter 1 to 100 numbers.")

        except ValueError:
            print("Please enter valid integers.")


# Interactive menu for the recursion toolkit.
def main():
    print("================================")
    print("       RECURSION TOOLKIT")
    print("================================")
    print("Student: Antonio Caracas Celeste")
    print("Section: IV-BSIT-A")

    while True:
        print("\n===== MAIN MENU =====")
        print("[1] Factorial")
        print("[2] Fibonacci")
        print("[3] Sum of Numbers")
        print("[4] Recursive Search")
        print("[5] Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            n = get_number("Enter a number: ", 100)
            print(f"Factorial of {n}: {factorial(n)}")

        elif choice == "2":
            n = get_number("Enter n: ", 30)

            print(f"Fibonacci at index {n}: {fibonacci(n)}")

            sequence = [fibonacci(i) for i in range(n)]
            print(f"First {n} terms: {sequence}")

        elif choice == "3":
            n = get_number("Enter a number: ", 500)
            print(f"Sum from 1 to {n}: {sum_numbers(n)}")

        elif choice == "4":
            items = get_items()

            while True:
                try:
                    target = int(input("Enter target number: "))
                    break

                except ValueError:
                    print("Please enter a valid integer.")

            result = search(items, target)

            print("Items:", items)
            print("Target:", target)
            print("Search result:", result)

            if result:
                print("Target found in the list.")
            else:
                print("Target not found in the list.")

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()