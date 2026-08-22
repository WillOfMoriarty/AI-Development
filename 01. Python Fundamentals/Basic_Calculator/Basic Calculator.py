# Function to add two numbers
def add (x, y):
    return x + y

# Function to Substract two numbers
def subtract(x,y):
    return x - y

# Function to multiply two numbers
def multiply(x,y):
    return x * y

# Function to divide two numbers
def divide(x,y):
    if y == 0:
        return "Error! Division by Zero not allowed"
    else:
        return x / y

def calculator():
    print("Select Operation")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    while True:
        choice = input("Enter choices (1/2/3/4): ")

        if choice in ['1', '2', '3', '4']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")

            if choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")

            if choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")

            if choice == '4':
                print(f"{num1} / {num2} = {divide(num1, num2)}")
            
        while True:
            next_calculation = input("Do you want to perform another calculation? (yes/no): ").lower().strip()
            
            if next_calculation in ['yes', 'no']:
                break 
            print("Invalid input! Please type 'yes' or 'no'.")

        if next_calculation == 'no':
            print("Exiting Calculator. Goodbye!")
            break

calculator()