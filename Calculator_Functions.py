
# Function to add two numbers
def add(a, b):
    # return sum of a and b
    return a + b


# Function to subtract two numbers
def subtract(a, b):
    # return difference of a and b
    return a - b


# Function to multiply two numbers
def multiply(a, b):
    # return product of a and b
    return a * b


# Function to divide two numbers
def divide(a, b):
    # check division by zero to avoid runtime error
    if b == 0:
        return "Error: Division by zero is not allowed"
    else:
        return a / b


# Function to find modulus (remainder)
def modulus(a, b):
    # check division by zero
    if b == 0:
        return "Error: Division by zero is not allowed"
    else:
        return a % b


# Function to calculate power
def power(a, b):
    # return a raised to power b
    return a ** b


# Main calculator function with menu
def calculator():

    while True:
        # Display menu options
        print("\n===== CALCULATOR MENU =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. Exit")

        # Take user choice
        choice = input("Enter your choice (1-7): ")

        # Exit condition
        if choice == '7':
            print("Exiting calculator... Thank you!")
            break

        # Take numbers from user
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except:
            print("Invalid input. Please enter numeric values.")
            continue

        # Call appropriate function based on choice
        if choice == '1':
            result = add(num1, num2)
            print("Result:", result)

        elif choice == '2':
            result = subtract(num1, num2)
            print("Result:", result)

        elif choice == '3':
            result = multiply(num1, num2)
            print("Result:", result)

        elif choice == '4':
            result = divide(num1, num2)
            print("Result:", result)

        elif choice == '5':
            result = modulus(num1, num2)
            print("Result:", result)

        elif choice == '6':
            result = power(num1, num2)
            print("Result:", result)

        else:
            print("Invalid choice. Please select from 1 to 7.")


# Call the main calculator function to start program
calculator()