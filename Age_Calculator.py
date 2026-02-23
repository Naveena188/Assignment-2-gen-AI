
# Import datetime module to get current year
from datetime import datetime

# Step 1: Take birth year input from user
birth_year = int(input("Enter your birth year: "))

# Step 2: Get current year automatically from system
current_year = datetime.now().year

# Step 3: Calculate age in years
age_years = current_year - birth_year

# Step 4: Calculate age in months
age_months = age_years * 12

# Step 5: Calculate age in days (approximate calculation)
age_days = age_years * 365

# Step 6: Calculate age in hours
age_hours = age_days * 24

# Step 7: Calculate age in minutes
age_minutes = age_hours * 60

# Step 8: Calculate years remaining until age 100
years_to_100 = 100 - age_years

# Step 9: Display all results
print("\n=== AGE DETAILS ===")

print("Current year:", current_year)
print("Your age in years:", age_years)
print("Your age in months:", age_months)
print("Your age in days:", age_days)
print("Your age in hours:", age_hours)
print("Your age in minutes:", age_minutes)

# Step 10: Display years remaining to reach 100
if years_to_100 > 0:
    print("Years remaining to reach 100:", years_to_100)
else:
    print("You have already reached or crossed 100 years")

# End of program