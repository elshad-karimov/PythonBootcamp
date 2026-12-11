# Subsets and Supersets

animals = {"dog", "cat", "robin", "swallow"}
birds = {"robin", "swallow"}

# Subset: issubset() or <=
result = birds.issubset(animals)
print(result)
result = animals.issubset(birds)
print(result)
print(birds <= animals)

# A set is a subset of itself
print(birds.issubset(birds))
print(animals <= animals)

# Proper subset: only the < operator (sets can't be identical)
print(birds < animals)
print(birds <= birds)
print(birds < birds)

# Superset: issuperset() or >=
print(animals.issuperset(birds))
print(birds.issuperset(animals))
print(animals >= birds)

# Proper superset: only the > operator
print(animals > birds)
print(animals > animals)
print(animals >= animals)

# isdisjoint(): True when the sets have no common elements
print(animals.isdisjoint(birds))
fish = {"salmon", "tuna", "trout"}
print(animals.isdisjoint(fish))
