
# Step 1: Take first number input from user
num1 = float(input("Enter first number: "))

# Step 2: Take second number input from user
num2 = float(input("Enter second number: "))

# Step 3: Perform arithmetic operations

# Addition
addition = num1 + num2

# Subtraction
subtraction = num1 - num2

# Multiplication
multiplication = num1 * num2

# Division (check to avoid division by zero)
if num2 != 0:
    division = num1 / num2
else:
    division = "Cannot divide by zero"

# Modulus (remainder)
if num2 != 0:
    modulus = num1 % num2
else:
    modulus = "Cannot find modulus with zero"

# Exponentiation (power)
power = num1 ** num2

# Step 4: Display results
print("\nResults:")

print(num1, "+", num2, "=", addition)
print(num1, "-", num2, "=", subtraction)
print(num1, "*", num2, "=", multiplication)
print(num1, "/", num2, "=", division)
print(num1, "%", num2, "=", modulus)
print(num1, "^", num2, "=", power)

# End of program