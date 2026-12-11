# Set Subtraction

fruits = {"apple", "orange", "cucumber", "grape", "pear", "lemon"}
vegetables = {"cucumber", "onion", "garlic", "pepper", "broccoli"}

# difference() method: elements of the first set that are not in the second
difference = fruits.difference(vegetables)
print(difference)

# The order matters here
difference1 = vegetables.difference(fruits)
print(difference1)

# Minus operator
difference = fruits - vegetables
print(difference)
difference1 = vegetables - fruits
print(difference1)

# Delete restricted items: no loop needed with subtraction
general_items = {
    "Sand toys",
    "Beach towels",
    "Beach umbrella",
    "Camp chair",
    "Snacks",
    "Hats",
    "Camera",
    "Sunglasses",
    "Alcholic Drinks",
    "Non Alcholic Drinks",
    "Sigarettes",
    "Sharp Objects"
}

restricted_items = {
    "Non Alcholic Drinks",
    "Sigarettes",
    "Sharp Objects",
    "Amplified Audio",
    "Drugs"
    }

user_input = input("Select Beach Type (1 - Family beach, 2 - Normal Beach):  ")
if user_input == "1":
    general_items = general_items - restricted_items
else:
    general_items.discard("Drugs")
print("See below the list of items that you can take.")
for item in general_items:
    print(f"\t{item}")
