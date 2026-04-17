
def reverse_sort(name_list):
    return sorted(name_list, reverse=True)

total = int(input("How many students? "))
students = []
for i in range(total):
    entry = input(f"Name {i + 1}: ")
    students.append(entry)

ordered = reverse_sort(students)

print("\nSorted in reverse alphabetical order:")
for i, name in enumerate(ordered, 1):
    print(f"  {i}. {name}")
