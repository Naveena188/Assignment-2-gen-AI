
# Step 1: Display pattern menu
print("Choose a pattern to print:")
print("1. Pattern 1 (Increasing numbers)")
print("2. Pattern 2 (Same number in each row)")
print("3. Pattern 3 (Reverse decreasing pattern)")
print("4. Pattern 4 (Pyramid pattern)")

# Step 2: Take user's choice
choice = int(input("Enter your choice (1-4): "))

# Step 3: Take height input
height = int(input("Enter the height of the pattern: "))

# Step 4: Pattern 1
# Example:
# 1
# 1 2
# 1 2 3
if choice == 1:
    print("\nPattern 1:")
    for i in range(1, height + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()  # move to next line


# Step 5: Pattern 2
# Example:
# 1
# 2 2
# 3 3 3
elif choice == 2:
    print("\nPattern 2:")
    for i in range(1, height + 1):
        for j in range(i):
            print(i, end=" ")
        print()


# Step 6: Pattern 3
# Example:
# 5 4 3 2 1
# 4 3 2 1
# 3 2 1
elif choice == 3:
    print("\nPattern 3:")
    for i in range(height, 0, -1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()


# Step 7: Pattern 4 (Pyramid)
# Example:
#     1
#    121
#   12321
elif choice == 4:
    print("\nPattern 4:")
    for i in range(1, height + 1):

        # Print spaces for pyramid alignment
        for space in range(height - i):
            print(" ", end="")

        # Print increasing numbers
        for j in range(1, i + 1):
            print(j, end="")

        # Print decreasing numbers
        for j in range(i - 1, 0, -1):
            print(j, end="")

        print()


# Step 8: Invalid choice handling
else:
    print("Invalid choice. Please select between 1 and 4.")

# End of program