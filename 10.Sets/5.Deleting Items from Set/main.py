# Deleting Items from Set

fruits = {"apple", "orange", "grape", "lemon"}
print(fruits)

# 1. clear(): removes all elements
fruits.clear()
print(fruits)  # set()

# 2. remove(): raises KeyError if the item doesn't exist
fruits = {"apple", "orange", "grape", "lemon"}
fruits.remove("orange")
print(fruits)
# fruits.remove("pear")  # KeyError: 'pear'

# 3. discard(): no error if the item doesn't exist
fruits.discard("apple")
print(fruits)
fruits.discard("pear")
print(fruits)

fruits = {"apple", "orange", "grape", "lemon"}
remove_list = ["apple", "pear"]
print(fruits)
for item in remove_list:
    fruits.discard(item)  # with remove() this loop would stop with KeyError
print(fruits)

# 4. pop(): removes a random element
fruits = {"apple", "orange", "grape", "lemon"}
fruits.pop()
print(fruits)

fruits.clear()
# fruits.pop()  # KeyError: 'pop from an empty set'
fruits.discard("apple")  # fine on an empty set
print(fruits)
