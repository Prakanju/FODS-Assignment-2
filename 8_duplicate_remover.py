
count = int(input("How many numbers would you like to enter? "))
num_list = []
for i in range(count):
    item = int(input(f"Number {i + 1}: "))
    num_list.append(item)

cleaned = sorted(set(num_list))

print(f"\nOriginal list        : {num_list}")
print(f"After removing duplicates and sorting: {cleaned}")
