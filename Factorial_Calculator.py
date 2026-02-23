
# Step 1: Take number input from the user
number = int(input("Enter a number: "))

# Step 2: Check if number is negative
if number < 0:
    print("Factorial is not defined for negative numbers.")

# Step 3: Factorial of 0 is always 1
elif number == 0:
    print("0! = 1")

# Step 4: Calculate factorial for positive numbers
else:
    factorial = 1  # variable to store factorial result

    print("\nStep-by-step calculation:")

    # Use loop to multiply numbers from 1 to given number
    for i in range(number, 0, -1):
        print(i, end="")   # print current number
        factorial = factorial * i   # multiply with factorial

        # Print multiplication symbol except for last number
        if i != 1:
            print(" × ", end="")

    # Step 5: Display final result
    print(" =", factorial)

# End of program