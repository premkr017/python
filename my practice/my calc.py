num1 = input("enter first number:")

num2 = input("enter second number:")

operation = input("enter operation (+,-,*,/):")
if operation == "+":
    result = float(num1) + float(num2)
elif operation == "-":
    result = float(num1) - float(num2)
elif operation == "*":
    result = float(num1) * float(num2)
elif operation == "/":
    result = float(num1) / float(num2)
else:
    result = "invalid operation"

    print(f"Result: {result}")
