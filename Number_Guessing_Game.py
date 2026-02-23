
# Step 1: Import random module to generate random number
import random

# Step 2: Generate random number between 1 and 100
secret_number = random.randint(1, 100)

# Step 3: Set maximum attempts
max_attempts = 7

print("=== Number Guessing Game ===")
print("Guess the number between 1 and 100")
print("You have", max_attempts, "attempts")

# Step 4: Use loop to allow multiple attempts
for attempt in range(1, max_attempts + 1):

    # Take guess input from user
    guess = int(input("Enter your guess: "))

    # Check if guess is correct
    if guess == secret_number:
        print("Congratulations! You guessed the correct number.")
        print("You guessed it in", attempt, "attempt(s).")
        break

    # If guess is too low
    elif guess < secret_number:
        print("Your guess is too LOW.")

    # If guess is too high
    else:
        print("Your guess is too HIGH.")

    # Show remaining attempts
    remaining_attempts = max_attempts - attempt
    print("Attempts remaining:", remaining_attempts)

# Step 5: If user fails after all attempts
if guess != secret_number:
    print("\nYou failed to guess the number.")
    print("The correct number was:", secret_number)

# End of program