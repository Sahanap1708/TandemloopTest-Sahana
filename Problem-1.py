class Calculator:
    def calculate(self, a, b, operation):
        if operation.lower() == "add":
            return a + b
        elif operation.lower() == "sub":
            return a - b
        elif operation.lower() == "mul":
            return a * b
        elif operation.lower() == "div":
            if b != 0:
                return a / b
            else:
                return "Error: Division by zero"
        else:
            return "Invalid operation"


if __name__ == "__main__":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operation (add/sub/mul/div): ")
    
    calc = Calculator()
    result = calc.calculate(a, b, op)
    print("Result:", result)
