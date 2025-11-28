def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    # Return None to indicate a failure, rather than a string
    if y == 0:
        return None
    return x / y

def get_number(prompt):
    """
    Repeatedly asks the user for input until a valid number is entered.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

def calculator():
    print("--- Simple Python Calculator ---")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("Q. Quit")

    while True:
        choice = input("\nEnter choice (1/2/3/4 or Q): ").upper()

        if choice == 'Q':
            print("Exiting calculator. Goodbye!")
            break

        if choice in ('1', '2', '3', '4'):
            # usage of the new helper function makes this section much cleaner
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            
            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")
            
            elif choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")
            
            elif choice == '4':
                result = divide(num1, num2)
                if result is None:
                    print("Error! Division by zero is not allowed.")
                else:
                    print(f"{num1} / {num2} = {result}")
        else:
            print("Invalid Menu Choice. Please try again.")

if __name__ == "__main__":
    calculator()