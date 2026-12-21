

def generate_calculator(operator, num1, num2):

    if operator not in ["+", "-", "*", "/"]:
        return "Enter a valid operator"

    elif operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Cannot divide by zero"
        else:
            return num1 / num2
