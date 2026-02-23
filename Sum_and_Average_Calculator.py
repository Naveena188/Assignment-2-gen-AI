
# Step 1: Ask user how many numbers they want to enter
count = int(input("How many numbers do you want to enter: "))

# Step 2: Initialize variables
total_sum = 0          # to store sum of numbers
numbers_list = []      # to store all numbers

# Step 3: Take numbers input using loop
for i in range(1, count + 1):

    # Take number input
    number = float(input("Enter number " + str(i) + ": "))

    # Add number to sum
    total_sum = total_sum + number

    # Store number in list
    numbers_list.append(number)

# Step 4: Calculate average
average = total_sum / count

# Step 5: Find maximum and minimum numbers
maximum_number = max(numbers_list)
minimum_number = min(numbers_list)

# Step 6: Display results
print("\n=== RESULT ===")

print("Sum of numbers:", total_sum)
print("Average:", average)
print("Maximum number:", maximum_number)
print("Minimum number:", minimum_number)

# End of program