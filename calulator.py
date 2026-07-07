def calculator():
    print("Simple Python Calculator")
    print("Operations: +, -, *, /, ** (power), % (modulus)")
    print("Type 'q' to quit\n")

    while True:
        expr = input("Enter expression (e.g., 5 + 3): ")

        if expr.lower() == 'q':
            print("Goodbye!")
            break

        try:
            # Split into num1, operator, num2
            parts = expr.split()
            if len(parts) != 3:
                print("Invalid format. Use: number operator number (e.g., 5 + 3)\n")
                continue

            num1, op, num2 = parts
            num1 = float(num1)
            num2 = float(num2)

            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                if num2 == 0:
                    print("Error: Division by zero\n")
                    continue
                result = num1 / num2
            elif op == '**':
                result = num1 ** num2
            elif op == '%':
                if num2 == 0:
                    print("Error: Division by zero\n")
                    continue
                result = num1 % num2
            else:
                print(f"Unknown operator: {op}\n")
                continue

            # Print as int if it's a whole number
            if result == int(result):
                result = int(result)

            print(f"Result: {result}\n")

        except ValueError:
            print("Invalid numbers entered. Try again.\n")


if __name__ == "__main__":
    calculator()