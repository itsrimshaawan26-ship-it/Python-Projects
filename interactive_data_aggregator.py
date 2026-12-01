# Simple Interactive Data Aggregator

numbers = []  # Store the numbers entered by the user

print("Enter numbers one by one.")
print("Type done when you finish.\n")

while True:
    user_input = input("Enter a number or done: ")

    # Stop asking for numbers
    if user_input.lower() == "done":
        break

    # Check if the input is a number
    if user_input.replace(".", "", 1).isdigit():
        number = float(user_input)
        numbers.append(number)
        print("Number added!")
    else:
        print("Please enter a valid number.")

# Show the results
if len(numbers) > 0:
    total = sum(numbers)
    average = total / len(numbers)

    print("\n--- Results ---")
    print("Numbers:", numbers)
    print("Total:", total)
    print("Average:", average)
else:
    print("No numbers were entered.")
