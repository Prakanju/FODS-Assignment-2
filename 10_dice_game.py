
import random

rolled = random.randint(1, 6)

print("=== Dice Guessing Game ===")
print("The dice shows a value between 1 and 6.")
print("Can you guess it?\n")

attempt = int(input("Your guess (1-6): "))

if attempt == rolled:
    print(f"\nSpot on! The dice showed {rolled}.")
    print("Result: :-)")
elif abs(attempt - rolled) == 1:
    print(f"\nSo close! The dice actually showed {rolled}.")
    print("Result: :-|")
else:
    print(f"\nNot quite! The dice showed {rolled}.")
    print("Result: :-(")
