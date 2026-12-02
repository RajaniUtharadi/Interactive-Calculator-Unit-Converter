
def calculator():
    print("\n--- Basic Calculator ---")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            break
        except ValueError:
            print("Invalid input! Please enter numbers.")

    print("\n1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Choose operation (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        print("Invalid choice! Try again.")

    if choice == "1":
        print("Result:", num1 + num2)
    elif choice == "2":
        print("Result:", num1 - num2)
    elif choice == "3":
        print("Result:", num1 * num2)
    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero!")
        else:
            print("Result:", num1 / num2)


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")

    while True:
        choice = input("Choose conversion (1-2): ")

        if choice in ["1", "2"]:
            break
        print("Invalid choice! Try again.")

    while True:
        try:
            value = float(input("Enter value: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    if choice == "1":
        print("Miles:", value * 0.621371)
    else:
        print("Fahrenheit:", (value * 9/5) + 32)


def currency_converter():
    print("\n--- Currency Converter ---")
    print("1. INR to USD")
    print("2. USD to INR")

    rates = {
        "1": 1 / 90,
        "2": 90
    }

    while True:
        choice = input("Choose conversion (1-2): ")

        if choice in rates:
            break
        print("Invalid choice! Try again.")

    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            break
        except ValueError:
            print("Enter a valid amount.")

    print("Converted amount:", round(amount * rates[choice], 2))


def main():
    while True:
        print("\n==============================")
        print(" INTERACTIVE CALCULATOR")
        print("==============================")
        print("1. Basic Calculator")
        print("2. Unit Converter")
        print("3. Currency Converter")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            calculator()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            currency_converter()
        elif choice == "4":
            print("Thank you for using the calculator!")
            break
        else:
            print("Invalid choice! Please try again.")


main()
