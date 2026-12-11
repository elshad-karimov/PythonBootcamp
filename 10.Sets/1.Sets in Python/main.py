# Sets in Python

# 1. Curly braces (no key: value pairs, so it's a set, not a dictionary)
fruits = {"apple", "pear", "lemon", "grape", "orange"}
print(fruits)
print(type(fruits))

print(type({1: "one", 2: "two"}))  # dict
print(type([1, 2, 3]))             # list
print(type((1, 2, 3)))             # tuple

# 2. set() function takes an iterable: list, tuple or string
fruits = set(["apple", "pear", "lemon", "grape", "orange"])
print(fruits)
fruits = set(("apple", "pear", "lemon", "grape", "orange"))
print(fruits)
string_set = set("apple")
print(string_set)

# Empty set: {} makes a dictionary, so use set()
empty = {}
print(type(empty))
empty = set()
print(type(empty))

# Sets are unordered: the print order can change between runs
fruits = {"apple", "pear", "lemon", "grape", "orange"}
print(fruits)
for fruit in fruits:
    print(fruit)

# No indexing or slicing:
# print(fruits[0])  # TypeError: 'set' object is not subscriptable

# Order doesn't matter when comparing sets
fruits1 = {"grape", "apple", "pear", "lemon", "orange"}
print(fruits == fruits1)

# Duplicates are not allowed
string_set = set("apple")
print(string_set)
fruits = set(["apple", "apple", "grape", "lemon", "lemon"])
print(fruits)

# Elements can be different types, but must be immutable
fruits = {"apple", "pear", "lemon", 1, 2, 3, (4, 5, 6)}
print(fruits)
# fruits = {"apple", [4, 5, 6]}  # TypeError: unhashable type: 'list'
