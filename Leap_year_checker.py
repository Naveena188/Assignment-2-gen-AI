
# Step 1: Take year input from the user
year = int(input("Enter a year: "))

# Step 2: Check leap year condition
# A leap year is:
# divisible by 4 AND
# (not divisible by 100 OR divisible by 400)

if year % 400 == 0:
    # If divisible by 400, it is definitely a leap year
    print(year, "is a Leap Year.")
    print("Reason: It is divisible by 400.")

elif year % 100 == 0:
    # If divisible by 100 but not 400, it is not a leap year
    print(year, "is NOT a Leap Year.")
    print("Reason: It is divisible by 100 but not divisible by 400.")

elif year % 4 == 0:
    # If divisible by 4 but not by 100, it is a leap year
    print(year, "is a Leap Year.")
    print("Reason: It is divisible by 4 but not divisible by 100.")

else:
    # Otherwise, it is not a leap year
    print(year, "is NOT a Leap Year.")
    print("Reason: It is not divisible by 4.")

# End of program