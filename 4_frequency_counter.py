

def element_frequency(items):
    tally = {}
    for item in items:
        tally[item] = tally.get(item, 0) + 1
    return tally

sample1 = [1, 2, 3, 2, 4, 3, 2, 1]
sample2 = ['a', 'b', 'a', 'c', 'b', 'a']
sample3 = [10, 20, 10, 30, 20, 40, 10, 30, 20]

print("Sample 1:", sample1)
print("Frequency:", element_frequency(sample1))
print()

print("Sample 2:", sample2)
print("Frequency:", element_frequency(sample2))
print()

print("Sample 3:", sample3)
print("Frequency:", element_frequency(sample3))
