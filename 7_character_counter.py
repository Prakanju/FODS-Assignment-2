
def key_value(sentence):
    freq = {}
    for ch in sentence:
        if ch != ' ':
            freq[ch] = freq.get(ch, 0) + 1
    return freq

text = input("Enter a sentence: ")
counts = key_value(text)

print("\nCharacter counts (spaces ignored):")
for ch, count in counts.items():
    print(f"  '{ch}' -> {count}")
