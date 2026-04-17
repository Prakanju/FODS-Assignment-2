
def addition(x, y):
    return x + y

def multiplication(x, y):
    return x * y

def division(x, y):
    if y != 0:
        return x / y
    return "Division by zero is undefined"

def floor_div(x, y):
    if y != 0:
        return x // y
    return "Division by zero is undefined"

def power(x, y):
    return x ** y

p = float(input("Enter first number: "))
q = float(input("Enter second number: "))

print("\n" + "-" * 42)
print("       Calculation Results")
print("-" * 42)
print(f"1. Addition        : {p} + {q} = {addition(p, q)}")
print(f"2. Multiplication  : {p} * {q} = {multiplication(p, q)}")
print(f"3. Division        : {p} / {q} = {division(p, q)}")
print(f"4. Floor Division  : {p} // {q} = {floor_div(p, q)}")
print(f"5. Exponentiation  : {p} ** {q} = {power(p, q)}")
print("-" * 42)
