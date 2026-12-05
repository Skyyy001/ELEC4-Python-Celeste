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


# Initial testing of the recursive functions.
if __name__ == "__main__":
    print("================================")
    print("       RECURSION TOOLKIT")
    print("================================")
    print("Student: Antonio Caracas Celeste")
    print("Section: IV-BSIT-A")

    print("\n===== FACTORIAL =====")
    print("Factorial of 5:", factorial(5))

    print("\n===== FIBONACCI =====")
    print("Fibonacci at index 7:", fibonacci(7))

    sequence = [fibonacci(i) for i in range(8)]
    print("First 8 terms:", sequence)

    print("\n===== SUM OF NUMBERS =====")
    print("Sum from 1 to 10:", sum_numbers(10))

    print("\n===== RECURSIVE SEARCH =====")
    items = [10, 20, 30, 40, 50]

    print("Items:", items)
    print("Search for 30:", search(items, 30))
    print("Search for 99:", search(items, 99))