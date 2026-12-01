import random

# Choose a random number from 1 to 100
secret_number = random.randint(1, 100)

# Count the number of guesses
guess_count = 0
won = False

print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
print("You have 7 chances to guess it.")

while guess_count < 7:
    try:
        guess = int(input("Enter your guess: "))
        guess_count += 1

        if guess < secret_number:
            print("Too low! Try a bigger number.")
        elif guess > secret_number:
            print("Too high! Try a smaller number.")
        else:
            print("Congratulations! You guessed the correct number.")
            print("You used", guess_count, "guess(es).")
            won = True
            break

    except ValueError:
        print("Please enter a valid whole number.")

if not won and guess_count == 7:
    print("Sorry! You have used all 7 chances.")
    print("The correct number was", secret_number)
