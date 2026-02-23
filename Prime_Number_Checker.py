
# -------------------------------
# Part 1: Check single number
# -------------------------------

# Step 1: Take number input from the user
number = int(input("Enter a number to check if it is prime: "))

# Step 2: Check prime condition
if number <= 1:
    print(number, "is NOT a prime number.")

elif number == 2:
    print(number, "is a PRIME number.")

else:
    is_prime = True   # assume number is prime

    # Check divisibility from 2 to number-1
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break   # stop loop if divisible

    # Display result
    if is_prime:
        print(number, "is a PRIME number.")
    else:
        print(number, "is NOT a prime number.")


# -------------------------------
# Part 2: Find prime numbers in range
# -------------------------------

# Step 3: Take range input from user
start = int(input("\nEnter start of range: "))
end = int(input("Enter end of range: "))

print("\nPrime numbers in the range are:")

# Step 4: Loop through each number in range
for num in range(start, end + 1):

    # Prime numbers are greater than 1
    if num > 1:

        is_prime = True

        # Check divisibility
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        # Print prime number
        if is_prime:
            print(num, end=" ")

# End of program