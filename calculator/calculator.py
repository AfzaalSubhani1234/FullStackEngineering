
operator = input("Enter operator (+, -, *, /): ")


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if operator not in ["+", "-", "*", "/"]:
    print("Enter a valid operator")


elif operator == "+":
    print(num1 + num2)

elif operator == "-":
    print(num1 - num2)

elif operator == "*":
    print(num1 * num2)

elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(num1 / num2)
