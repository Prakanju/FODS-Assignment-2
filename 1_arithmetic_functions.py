
def show_results(x, y):
    total    = x + y
    diff     = x - y
    product  = x * y

    print(f"\nOperations on {x} and {y}:")
    print(f"Sum        : {x} + {y} = {total}")
    print(f"Difference : {x} - {y} = {diff}")
    print(f"Product    : {x} * {y} = {product}")
    if y != 0:
        print(f"Quotient   : {x} / {y} = {x / y:.2f}")
    else:
        print("Quotient   : Division by zero is not allowed")

first  = int(input("Enter the first integer: "))
second = int(input("Enter the second integer: "))
show_results(first, second)
