# Union Set

fruits = {"apple", "orange", "grape", "pear", "lemon", "cucumber"}
vegetables = {"cucumber", "onion", "garlic", "pepper", "broccoli"}

# union() method
all_together1 = fruits.union(vegetables)
print(all_together1)

# union is commutative: the order of the sets doesn't matter
all_together2 = vegetables.union(fruits)
print(all_together2)
print(all_together1 == all_together2)

# Pipe operator
all_together3 = fruits | vegetables
print(all_together3)
all_together3 = vegetables | fruits
print(all_together3)
