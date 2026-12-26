# Calculator App v 0.1
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: cannot divide by zero"
    return x / y

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    while True:
        op = input("Choose operation (+, -, *, /) or 'q' to quit: ").strip()
        if op.lower() == "q":
            break
        if op not in operations:
            print("Invalid operation.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        result = operations[op](num1, num2)
        print(f"Result: {result}\n")

if __name__ == "__main__":
    calculator()
