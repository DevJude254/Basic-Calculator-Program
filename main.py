# main.py# This is a simple calculator module
x = input("Enter first number: ")
operation = input("Enter operation (+, -, *, /): ")
y = input("Enter second number: ")
# This module performs basic arithmetic operations based on user input
if operation == '+':
    result = float(x) + float(y)
elif operation == '-':
    result = float(x) - float(y)
elif operation == '*':
    result = float(x) * float(y)
elif operation == '/':
    result = float(x) / float(y) if float(y) != 0 else "Cannot divide by zero"
else:
    result = "Invalid operation"

print(f"The result is: {x} {operation} {y} = {result}")