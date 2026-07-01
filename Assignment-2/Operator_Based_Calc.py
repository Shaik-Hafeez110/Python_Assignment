

# Operator-Based Calculator

n1 = int(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
n2 = int(input("Enter second number: "))
if op == "+":
    print("Result:", n1 + n2)
elif op == "-":
    print("Result:", n1 - n2)
elif op == "*":
    print("Result:", n1 * n2)
elif op == "/":
    if n2 != 0:
        print("Result:", n1 / n2)
    else:
        print("Division by zero error")
else:
    print("Invalid operator")