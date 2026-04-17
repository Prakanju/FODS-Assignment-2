
def find_country(country_list, target):
    for idx, name in enumerate(country_list):
        if name.lower() == target.lower():
            return idx
    return "Not Found in List"

nations = ["USA", "Canada", "India", "Australia", "Japan", "Germany"]
print("Available countries:", nations)

query  = input("\nEnter a country name to search: ")
result = find_country(nations, query)

if result == "Not Found in List":
    print(f"'{query}' was Not Found in List.")
else:
    print(f"'{query}' was found at index: {result}")
