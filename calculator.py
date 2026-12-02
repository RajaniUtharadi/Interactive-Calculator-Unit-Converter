
# Interactive Calculator & Unit Converter

# Conversion factors stored in one place
KM_TO_MILES = 0.621371
USD_TO_INR = 90.0
CELSIUS_FACTOR = 9 / 5
CELSIUS_OFFSET = 32


# Input validation
def get_number(message):
    while True:
        try:
            value = input(message).strip()

            if value == "":
                print("Input cannot be empty. Try again!")
                continue

            return float(value)

        except ValueError:
            print("Invalid input! Please enter a number.")


# Arithmetic operations
def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        print("Cannot divide by zero!")
        return None
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * KM_TO_MILES


def celsius_to_fahrenheit(celsius):
    return (celsius * CELSIUS_FACTOR) + CELSIUS_OFFSET


# Currency conversion functions
def inr_to_usd(amount):
    return amount / USD_TO_INR


def usd_to_inr(amount):
    return amount * USD_TO_INR


# Basic calculator
def calculator():
    print("\n--- Basic Calculator ---")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose operation: ").strip()

    operations = {
        "1": addition,
        "2": subtraction,
        "3": multiplication,
        "4": division
    }

    if choice not in operations:
        print("Invalid operation!")
        return

    result = operations[choice](num1, num2)

    if result is not None:
        print("Result:", result)


# Unit converter
def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")

    choice = input("Choose conversion: ").strip()

    if choice not in ["1", "2"]:
        print("Invalid conversion!")
        return

    value = get_number("Enter value: ")

    if choice == "1":
        print("Miles:", km_to_miles(value))
    else:
        print("Fahrenheit:", celsius_to_fahrenheit(value))


# Currency converter
def currency_converter():
    print("\n--- Currency Converter ---")
    print("1. INR to USD")
    print("2. USD to INR")

    choice = input("Choose conversion: ").strip()

    if choice not in ["1", "2"]:
        print("Invalid conversion!")
        return

    amount = get_number("Enter amount: ")

    if amount < 0:
        print("Amount cannot be negative!")
        return

    if choice == "1":
        print("USD:", round(inr_to_usd(amount), 2))
    else:
        print("INR:", round(usd_to_inr(amount), 2))


# Main menu
def main():
    while True:
        print("\n==============================")
        print(" INTERACTIVE CALCULATOR")
        print("==============================")
        print("1. Basic Calculator")
        print("2. Unit Converter")
        print("3. Currency Converter")
        print("4. Quit")

        choice = input("Enter your choice: ").strip()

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


if __name__ == "__main__":
    main()
