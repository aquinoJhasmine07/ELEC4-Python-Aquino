# Name: Jhasmine M. Aquino
# Section: IV - BSIT - A
# Activity: P6: Recursion Toolkit
# Date: December 2, 2026  


# Base case: n == 0 (returns 1, because 0! = 1)
# Recursive call: n * factorial(n - 1) (ex. 3! = 3x2x1 )
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

# Base case: n == 0 returns 0, n == 1 returns 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# Base case: n == 0 (the sum is 0)
# Recursive call: n + sum_numbers(n - 1) (ex. n=3: 3+2+1=6)
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n-1)

# Base cases: Kapag empty na ang list, False ang result; kapag nahanap ang target, True
# Recursive call: search(items[1:], target)  -> checks the rest of the list
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)

while True:
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of numbers")
    print("4. Search")
    print("5. Exit")
    print("==================================")
    choice = input("Choose a function (1-5): ")

# Gets the factorial of the number entered by the user
    if choice == "1":
        n = int(input("Enter n: "))
        print(f"{n}! = {factorial(n)}")

# Displays the nth Fibonacci number and the first n terms
    elif choice == "2":
        n = int(input("Enter n: "))
        print(f"The nth Fibonacci number of {n} is {fibonacci(n)}")
        print(f"First {n} terms: ")
        for i in range(1, n + 1):
            print(fibonacci(i), end=" ")
        print()

# Gets the sum of numbers from 1 to n
    elif choice == "3":
        n = int(input("Enter n: "))
        print(f"The sum of numbers from 1 to {n} is {sum_numbers(n)}.")

# Checks kung nasa listahan ang target na hinahanap
    elif choice == "4":
        items = input("Enter items separated by spaces: ").split()
        target = input("Enter the target to search: ")
        if search(items, target):
            print(f"True: {target} is in the list.")
        else:
            print(f"False: {target} is not in the list.")
    elif choice == "5":
        print("Thank you for using RECURSION TOOLKIT!")
        break
    else:
        print("Invalid Choice! Choose (1-5)")

