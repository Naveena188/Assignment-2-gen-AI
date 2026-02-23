
# Function to count number of words
def count_words(text):
    # split text using space and count words
    words = text.split()
    return len(words)


# Function to count number of vowels
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    # check each character
    for char in text:
        if char in vowels:
            count += 1

    return count


# Function to count number of consonants
def count_consonants(text):
    vowels = "aeiouAEIOU"
    count = 0

    # check each character
    for char in text:
        # check if character is alphabet and not vowel
        if char.isalpha() and char not in vowels:
            count += 1

    return count


# Function to reverse text
def reverse_text(text):
    return text[::-1]


# Function to check palindrome
def is_palindrome(text):
    # remove spaces and convert to lowercase
    clean_text = text.replace(" ", "").lower()

    # compare with reversed text
    return clean_text == clean_text[::-1]


# Function to remove vowels from text
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    result = ""

    # add only non-vowel characters
    for char in text:
        if char not in vowels:
            result += char

    return result


# Function to count word frequency
def word_frequency(text):
    words = text.lower().split()
    frequency = {}

    # count each word
    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


# Function to find longest word
def longest_word(text):
    words = text.split()

    longest = ""

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest


# Main function to analyze text and display all results
def analyze_text(text):

    print("\n=== TEXT ANALYSIS ===")

    # Call each function and display result
    print("Words:", count_words(text))

    print("Vowels:", count_vowels(text))

    print("Consonants:", count_consonants(text))

    print("Reversed:", reverse_text(text))

    # Check palindrome result
    if is_palindrome(text):
        print("Palindrome: Yes")
    else:
        print("Palindrome: No")

    print("Without vowels:", remove_vowels(text))

    # Get longest word and its length
    longest = longest_word(text)
    print("Longest word:", longest, "(", len(longest), "letters )")

    # Display word frequency
    freq = word_frequency(text)

    print("Word Frequency:")
    for word in freq:
        print(word, ":", freq[word])


# Take input from user
user_text = input("Enter text: ")

# Call analyze function
analyze_text(user_text)

# End of program