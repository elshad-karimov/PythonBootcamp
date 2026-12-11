# Tuple vs List

# Lists are mutable
my_list = [1, 2, 3, 4, 5]
my_list[1] = "two"
print(my_list)

del my_list[1]
print(my_list)

my_list1 = [6, 7, 8, 9]
my_list = my_list1
print(my_list)

del my_list[:2]
print(my_list)

# Tuples are immutable
my_tuple = (1, 2, 3, 4, 5)
# my_tuple[1] = "two"   # TypeError: 'tuple' object does not support item assignment
# del my_tuple[1]       # TypeError: 'tuple' object doesn't support item deletion
print(my_tuple[:2])     # slicing to read works
# del my_tuple[:2]      # TypeError: slicing can't modify a tuple

# We can delete the entire tuple...
del my_tuple
# print(my_tuple)       # NameError: name 'my_tuple' is not defined

# ...or reassign the entire tuple
my_tuple = (1, 2, 3, 4, 5)
my_tuple1 = (6, 7, 8, 9)
my_tuple = my_tuple1
print(my_tuple)

# Built-in functions work with both (they don't change the content)
my_list = [6, 7, 8, 9, 10]
print(sum(my_tuple), sum(my_list))
print(max(my_tuple), max(my_list))

# Both have index() and count()
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple.index(1), my_list.index(6))
print(my_tuple.count(1), my_list.count(6))

# append, insert, remove, pop, clear, sort, reverse: list only
# my_tuple.append(6)    # AttributeError: 'tuple' object has no attribute 'append'
my_list.append(10)
print(my_list)

# Lists inside tuples and tuples inside lists
my_tuple = ([1, 2], [3, 4], [5, 6])
my_list = [(1, 2), (3, 4), (5, 6)]
print(my_tuple)
print(my_list)

print(my_list[0])
# my_list[0][0] = 10    # TypeError: a tuple inside a list still can't change

print(my_tuple[0])
my_tuple[0].append(3)   # a list inside a tuple can change
print(my_tuple)

# Only immutable values can be dictionary keys: a tuple works, a list doesn't
locations = {(40.7128, -74.0060): "New York"}
print(locations)
