

# Step 1: Take sentence input from the user
sentence = input("Enter a sentence: ")

# Step 2: Display the original sentence
print("\nOriginal sentence:", sentence)

# Step 3: Calculate total characters including spaces
total_characters_with_spaces = len(sentence)
print("Total characters (with spaces):", total_characters_with_spaces)

# Step 4: Calculate total characters excluding spaces
# We remove spaces using replace() and then count characters
total_characters_without_spaces = len(sentence.replace(" ", ""))
print("Total characters (without spaces):", total_characters_without_spaces)

# Step 5: Calculate total number of words
# split() separates words using spaces
words = sentence.split()
total_words = len(words)
print("Total words:", total_words)

# Step 6: Convert sentence to uppercase
uppercase_sentence = sentence.upper()
print("UPPERCASE:", uppercase_sentence)

# Step 7: Convert sentence to lowercase
lowercase_sentence = sentence.lower()
print("lowercase:", lowercase_sentence)

# Step 8: Convert sentence to title case (first letter of each word capital)
title_case_sentence = sentence.title()
print("Title Case:", title_case_sentence)

# Step 9: Display first word
if total_words > 0:
    first_word = words[0]
    print("First word:", first_word)
else:
    print("No words found")

# Step 10: Display last word
if total_words > 0:
    last_word = words[-1]
    print("Last word:", last_word)
else:
    print("No words found")

# Step 11: Reverse the sentence
# [::-1] reverses the string
reversed_sentence = sentence[::-1]
print("Reversed sentence:", reversed_sentence)

# End of program