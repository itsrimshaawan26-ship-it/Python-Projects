# Simple Banking System

# This is a global variable
balance = 1000

# This function adds money to the balance
def deposit():
    global balance  # Use the global balance variable

    amount = float(input("Enter amount to deposit: "))

    if amount > 0:
        balance = balance + amount
        print("Money deposited successfully!")
    else:
        print("Please enter a valid amount.")

# Show the menu again and again
while True:
    print("\n--- Simple Banking System ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Your balance is:", balance)

    elif choice == "2":
        deposit()

    elif choice == "3":
        print("Thank you for using our bank.")
        break

    else:
        print("Invalid choice. Try again.")
