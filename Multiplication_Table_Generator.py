
# Step 1: Take number input from the user
number = int(input("Enter the number: "))

# Step 2: Take range input from the user
range_end = int(input("Enter the range (end value): "))

# Step 3: Display heading
print("\nMultiplication Table of", number)
print("-----------------------------")

# Step 4: Use loop to generate multiplication table
for i in range(1, range_end + 1):

    # Calculate multiplication result
    result = number * i

    # Display result in proper format
    print(number, "x", i, "=", result)

# End of program