# Simple Calculator

# Ask the user to enter two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Show the available operations
print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1-4): ")

# Perform the selected operation
if choice == "1":
    print("Answer:", num1 + num2)
elif choice == "2":
    print("Answer:", num1 - num2)
elif choice == "3":
    print("Answer:", num1 * num2)
elif choice == "4":
    if num2 != 0:
        print("Answer:", num1 / num2)
    else:
        print("Cannot divide by zero.")
else:
    print("Invalid choice.")
