# Modifying Sets

fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
vegetables = {"onion", "cucumber", "garlic", "broccoli", "pepper"}

# Union: union() and | return a NEW set, the originals don't change
union_set = fruits.union(vegetables)
print(union_set)
print(fruits)
print(vegetables)
union_set = fruits | vegetables
print(union_set)

# |= and update() change the first set
fruits |= vegetables
print(fruits)
print(vegetables)

fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
vegetables |= fruits
print(fruits)
print(vegetables)

fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
vegetables = {"onion", "cucumber", "garlic", "broccoli", "pepper"}
fruits.update(vegetables)
print(fruits)

# Intersection
fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
intersect = fruits.intersection(vegetables)
print(intersect)
print(fruits)
print(vegetables)

intersect = fruits.intersection_update(vegetables)  # returns None
print(intersect)
print(fruits)

fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
intersect = fruits & vegetables
print(intersect)
fruits &= vegetables
print(fruits)

# Difference
fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
diff_set = fruits.difference(vegetables)
print(diff_set)
print(fruits)
print(vegetables)

diff_set = fruits.difference_update(vegetables)  # returns None
print(diff_set)
print(fruits)

fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
fruits -= vegetables
print(fruits)

# Symmetric difference
fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
sym_diff_set = fruits.symmetric_difference(vegetables)
print(sym_diff_set)
print(fruits)
print(vegetables)

sym_diff_set = fruits.symmetric_difference_update(vegetables)  # returns None
print(sym_diff_set)
print(fruits)

fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
fruits ^= vegetables
print(fruits)

fruits = {"lemon", "cucumber", "apple", "orange", "grape"}
vegetables ^= fruits
print(fruits)
print(vegetables)
