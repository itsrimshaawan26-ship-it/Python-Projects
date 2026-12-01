# Simple To-Do List Application

# Store some starting tasks in a list
tasks = ["Learn Python lists", "Build a to-do app"]

while True:
    print("\n--- To-Do List ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Clear All Tasks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Show all tasks
    if choice == "1":
        if len(tasks) == 0:
            print("Your to-do list is empty!")
        else:
            for number, task in enumerate(tasks, start=1):
                print(number, task)

    # Add a new task
    elif choice == "2":
        new_task = input("What task would you like to add? ")
        tasks.append(new_task)
        print("Task added!")

    # Remove a task
    elif choice == "3":
        if len(tasks) == 0:
            print("Your to-do list is empty!")
        else:
            for number, task in enumerate(tasks, start=1):
                print(number, task)

            try:
                task_number = int(input("Enter the number of the task to remove: "))

                # Check if the number is valid
                if 1 <= task_number <= len(tasks):
                    removed_task = tasks.pop(task_number - 1)
                    print(removed_task, "has been removed.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    # Remove all tasks
    elif choice == "4":
        tasks.clear()
        print("All tasks cleared!")

    # Exit the program
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
