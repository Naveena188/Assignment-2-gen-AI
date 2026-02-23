

# Run the program continuously until user chooses Exit
while True:

    # Step 1: Display menu options to the user
    print("\n=== Temperature Converter ===")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

    # Step 2: Take user's choice
    choice = input("Enter your choice (1-7): ")

    # Step 3: Exit condition
    if choice == "7":
        print("Exiting Temperature Converter...")
        break

    # Step 4: Take temperature input from user
    temperature = float(input("Enter temperature value: "))

    # Step 5: Perform conversion based on choice

    # Celsius to Fahrenheit
    if choice == "1":
        result = (temperature * 9/5) + 32
        print("Temperature in Fahrenheit:", result)

    # Fahrenheit to Celsius
    elif choice == "2":
        result = (temperature - 32) * 5/9
        print("Temperature in Celsius:", result)

    # Celsius to Kelvin
    elif choice == "3":
        result = temperature + 273.15
        print("Temperature in Kelvin:", result)

    # Kelvin to Celsius
    elif choice == "4":
        result = temperature - 273.15
        print("Temperature in Celsius:", result)

    # Fahrenheit to Kelvin
    elif choice == "5":
        result = (temperature - 32) * 5/9 + 273.15
        print("Temperature in Kelvin:", result)

    # Kelvin to Fahrenheit
    elif choice == "6":
        result = (temperature - 273.15) * 9/5 + 32
        print("Temperature in Fahrenheit:", result)

    # Step 6: Handle invalid choice
    else:
        print("Invalid choice. Please select between 1 and 7.")

# End of program