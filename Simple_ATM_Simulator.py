
# Step 1: Set initial account balance
balance = 10000   # initial balance is ₹10,000

# Step 2: Run ATM menu continuously until user chooses Exit
while True:

    # Display ATM menu options
    print("\n=== ATM SIMULATOR ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    # Take user choice
    choice = input("Enter your choice (1-4): ")

    # Step 3: Check balance
    if choice == "1":
        print("Your current balance is: ₹", balance)

    # Step 4: Deposit money
    elif choice == "2":
        deposit_amount = float(input("Enter amount to deposit: ₹"))

        # Check if amount is valid
        if deposit_amount > 0:
            balance = balance + deposit_amount
            print("Deposit successful.")
            print("Updated balance is: ₹", balance)
        else:
            print("Invalid deposit amount.")

    # Step 5: Withdraw money
    elif choice == "3":
        withdraw_amount = float(input("Enter amount to withdraw: ₹"))

        # Check if withdrawal amount is valid
        if withdraw_amount > balance:
            print("Insufficient balance.")

        elif balance - withdraw_amount < 500:
            print("Withdrawal denied.")
            print("Minimum balance of ₹500 must remain in account.")

        elif withdraw_amount > 0:
            balance = balance - withdraw_amount
            print("Withdrawal successful.")
            print("Updated balance is: ₹", balance)

        else:
            print("Invalid withdrawal amount.")

    # Step 6: Exit the program
    elif choice == "4":
        print("Thank you for using ATM.")
        break

    # Step 7: Handle invalid menu choice
    else:
        print("Invalid choice. Please select between 1 and 4.")

# End of program