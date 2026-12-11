# Set Symmetric Difference

fruits = {"apple", "orange", "cucumber", "grape", "pear", "lemon"}
vegetables = {"cucumber", "onion", "garlic", "pepper", "broccoli"}

# symmetric_difference(): elements that are NOT common to both sets
sym_diff = fruits.symmetric_difference(vegetables)
print(sym_diff)

# The order doesn't matter
sym_diff = vegetables.symmetric_difference(fruits)
print(sym_diff)

# Caret operator
print(fruits ^ vegetables)
print(vegetables ^ fruits)
