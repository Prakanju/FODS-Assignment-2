

collection = []

for i in range(3):
    print(f"\n--- Movie {i + 1} Details ---")
    name     = input("  Title        : ")
    director = input("  Director     : ")
    yr       = input("  Release Year : ")
    rating   = input("  Rating       : ")

    entry = {
        "title"   : name,
        "director": director,
        "year"    : yr,
        "rating"  : rating
    }
    collection.append(entry)

print("\n" + "*" * 55)
print("         Your Movie Collection")
print("*" * 55)
for idx, film in enumerate(collection, 1):
    print(f"\n[{idx}] {film['title']}")
    print(f"    Director     : {film['director']}")
    print(f"    Release Year : {film['year']}")
    print(f"    Rating       : {film['rating']}")
print("*" * 55)
