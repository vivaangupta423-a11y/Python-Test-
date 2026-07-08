def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def main():
    try:
        op = input("Enter operation (+, -, *, /): ")
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if op == "+":
            print("Result:", add(num1, num2))
        elif op == "-":
            print("Result:", subtract(num1, num2))
        elif op == "*":
            print("Result:", multiply(num1, num2))
        elif op == "/":
            print("Result:", divide(num1, num2))
        else:
            print("Invalid operation.")
    except ValueError:
        print("Error: Invalid input.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")


if __name__ == "__main__":
    main()