
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    result = 0
    for _ in range(abs(b)):
        result += a
    if b < 0:
        result = -result
    return result

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    quotient = 0
    remainder = abs(a)
    while remainder >= abs(b):
        remainder -= abs(b)
        quotient += 1
    if (a < 0) ^ (b < 0):
        quotient = -quotient
    return quotient, remainder

print("Simple Calculator (+, -, *, /)")
a = int(input("Enter first number: "))
op = input("Enter operator: ")
b = int(input("Enter second number: "))

if op == "+":
    print("Result:", add(a, b))
elif op == "-":
    print("Result:", subtract(a, b))
elif op == "*":
    print("Result:", multiply(a, b))
elif op == "/":
    print("Result:", divide(a, b))
else:
    print("Invalid operator")
