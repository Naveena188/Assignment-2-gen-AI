
# Step 1: Take total bill amount input from user
total_bill = float(input("Enter total bill amount: ₹"))

# Step 2: Take number of people input
number_of_people = int(input("Enter number of people: "))

# Step 3: Take tax percentage input
tax_percentage = float(input("Enter tax percentage: "))

# Step 4: Take tip percentage input
tip_percentage = float(input("Enter tip percentage: "))

# Step 5: Calculate tax amount
tax_amount = (total_bill * tax_percentage) / 100

# Step 6: Calculate bill amount after adding tax
bill_after_tax = total_bill + tax_amount

# Step 7: Calculate tip amount based on bill after tax
tip_amount = (bill_after_tax * tip_percentage) / 100

# Step 8: Calculate final total bill
final_total_bill = bill_after_tax + tip_amount

# Step 9: Calculate amount each person should pay
amount_per_person = final_total_bill / number_of_people

# Step 10: Display all bill details
print("\n=== BILL DETAILS ===")

print("Original bill amount: ₹", total_bill)
print("Tax amount: ₹", tax_amount)
print("Bill after tax: ₹", bill_after_tax)
print("Tip amount: ₹", tip_amount)
print("Final total bill: ₹", final_total_bill)
print("Amount per person: ₹", amount_per_person)

# End of program