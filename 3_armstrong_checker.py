

def check_armstrong(s):
    if not s.isdigit():
        return None
    power = len(s)
    total = sum(int(d) ** power for d in s)
    return total == int(s)

value = input("Enter a number to check: ")

result = check_armstrong(value)

if result is None:
    print("Invalid input! Please enter a positive integer.")
elif result:
    print(f"\n{value} is an Armstrong number!")
else:
    print(f"\n{value} is not an Armstrong number.")
