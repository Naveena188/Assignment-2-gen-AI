
# Step 1: Take input from the user
text = input("Enter a word or sentence: ")

# Step 2: Remove spaces and convert to lowercase
# This ensures correct checking even if user enters capital letters or spaces
clean_text = text.replace(" ", "").lower()

# Step 3: Reverse the text using slicing
reversed_text = clean_text[::-1]

# Step 4: Display original and reversed text
print("\nOriginal text:", clean_text)
print("Reversed text:", reversed_text)

# Step 5: Check if original and reversed text are same
if clean_text == reversed_text:
    print("Result: It is a PALINDROME.")
else:
    print("Result: It is NOT a palindrome.")

# Step 6 (Bonus): Check palindrome using loop method
is_palindrome = True

length = len(clean_text)

for i in range(length // 2):
    if clean_text[i] != clean_text[length - i - 1]:
        is_palindrome = False
        break

# Display loop method result
if is_palindrome:
    print("Loop Check: It is a PALINDROME.")
else:
    print("Loop Check: It is NOT a palindrome.")

# End of program