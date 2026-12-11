# Set Intersection

fruits = {"apple", "orange", "cucumber", "grape", "pear", "lemon"}
vegetables = {"cucumber", "onion", "garlic", "pepper", "broccoli"}

# intersection() method
intersect = fruits.intersection(vegetables)
print(intersect)
intersect1 = vegetables.intersection(fruits)
print(intersect1)

# & operator
intersect = fruits & vegetables
print(intersect)
intersect = vegetables & fruits
print(intersect)

# More than two sets
mixed = {"cucumber", "onion", "apple"}
print(fruits & vegetables & mixed)
print(fruits.intersection(vegetables, mixed))
print(set.intersection(fruits, vegetables, mixed))

# Creating sets with range()
for i in range(20):
    print(i)

set1 = set(range(20))
set2 = set(range(0, 20, 2))
set3 = set(range(0, 20, 3))
print(set1)
print(set2)
print(set3)
print(set.intersection(set1, set2, set3))
