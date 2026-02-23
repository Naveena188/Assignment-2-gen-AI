
# Function to convert decimal to binary
def decimal_to_binary(number):
    return bin(number)[2:]   # remove '0b' prefix


# Function to convert decimal to octal
def decimal_to_octal(number):
    return oct(number)[2:]   # remove '0o' prefix


# Function to convert decimal to hexadecimal
def decimal_to_hexadecimal(number):
    return hex(number)[2:].upper()   # remove '0x' prefix and convert to uppercase


# Function to check Armstrong number
def is_armstrong(number):

    # convert number to string to count digits
    num_str = str(number)
    num_digits = len(num_str)

    total = 0

    # calculate sum of digits raised to power of number of digits
    for digit in num_str:
        total += int(digit) ** num_digits

    # check condition
    return total == number


# Function to check Perfect number
def is_perfect(number):

    total = 0

    # find sum of proper divisors
    for i in range(1, number):
        if number % i == 0:
            total += i

    # check condition
    return total == number


# Function to check Strong number
def is_strong(number):

    # function to calculate factorial
    def factorial(n):
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

    total = 0

    # calculate sum of factorial of digits
    for digit in str(number):
        total += factorial(int(digit))

    # check condition
    return total == number


# Main function to display all results
def analyze_number(number):

    print("\n=== NUMBER ANALYSIS ===")

    # Display conversions
    print("Binary:", decimal_to_binary(number))
    print("Octal:", decimal_to_octal(number))
    print("Hexadecimal:", decimal_to_hexadecimal(number))

    # Check Armstrong number
    if is_armstrong(number):
        print("Armstrong: Yes")
    else:
        print("Armstrong: No")

    # Check Perfect number
    if is_perfect(number):
        print("Perfect: Yes")
    else:
        print("Perfect: No")

    # Check Strong number
    if is_strong(number):
        print("Strong: Yes")
    else:
        print("Strong: No")


# Take input from user
num = int(input("Enter decimal number: "))

# Call analysis function
analyze_number(num)

# End of program