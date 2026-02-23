

# Step 1: Take inputs from the user
age = int(input("Enter your age: "))
day = input("Enter day of the week: ").lower()  # convert to lowercase for easy comparison
number_of_tickets = int(input("Enter number of tickets: "))

# Step 2: Determine ticket price based on age
if age < 3:
    ticket_price = 0
    category = "Free"

elif age >= 3 and age <= 12:
    ticket_price = 150
    category = "Child"

elif age >= 13 and age <= 59:
    ticket_price = 300
    category = "Adult"

else:
    ticket_price = 200
    category = "Senior"

# Step 3: Calculate total base price
base_price = ticket_price * number_of_tickets

# Step 4: Check if discount applies (Friday to Sunday = 20%)
if day == "friday" or day == "saturday" or day == "sunday":
    discount = base_price * 0.20
else:
    discount = 0

# Step 5: Calculate final price after discount
final_price = base_price - discount

# Step 6: Display results
print("\n=== TICKET DETAILS ===")

print("Category:", category)
print("Price per ticket: ₹", ticket_price)
print("Number of tickets:", number_of_tickets)
print("Base price: ₹", base_price)
print("Discount: ₹", discount)
print("Final total price: ₹", final_price)

# End of program