
# Step 1: Take marks input for 5 subjects
subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))
subject4 = float(input("Enter marks for Subject 4: "))
subject5 = float(input("Enter marks for Subject 5: "))

# Step 2: Calculate total marks
total_marks = subject1 + subject2 + subject3 + subject4 + subject5

# Step 3: Calculate percentage
percentage = total_marks / 5

# Step 4: Determine grade based on percentage
if percentage >= 90:
    grade = "A+ (Outstanding)"

elif percentage >= 80:
    grade = "A (Excellent)"

elif percentage >= 70:
    grade = "B (Good)"

elif percentage >= 60:
    grade = "C (Average)"

elif percentage >= 50:
    grade = "D (Pass)"

else:
    grade = "F (Fail)"

# Step 5: Check pass or fail condition (each subject must be >= 40)
if (subject1 >= 40 and subject2 >= 40 and subject3 >= 40 and subject4 >= 40 and subject5 >= 40):
    result = "Pass"
else:
    result = "Fail"

# Step 6: Display all results
print("\n=== STUDENT RESULT ===")

print("Marks in Subject 1:", subject1)
print("Marks in Subject 2:", subject2)
print("Marks in Subject 3:", subject3)
print("Marks in Subject 4:", subject4)
print("Marks in Subject 5:", subject5)

print("Total marks:", total_marks)
print("Percentage:", percentage)
print("Grade:", grade)
print("Result:", result)

# End of program