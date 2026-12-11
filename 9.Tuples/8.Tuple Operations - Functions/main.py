# Tuple Operations / Functions

# + operator: concatenation
my_tuple = (1, 2, 3, 4, 5)
my_tuple1 = (6, 7, 8, 9, "10")
result_tuple = my_tuple + my_tuple1
print(result_tuple)

# * operator: repetition
my_tuple = (1,)
result = my_tuple * 5
print(result)

# in operator
my_tuple = (1, 2, 3, 4, 5)
print(1 in my_tuple)
print(7 in my_tuple)

# slicing
print(my_tuple[1:3])
print(my_tuple[:3])
print(my_tuple[:])
print(my_tuple[1:])

# Methods: only count() and index() (tuples are immutable)
my_tuple = (1, 2, 3, 5, 6, 6, 6, 6, 6, 5, 5, 5, 5)
print(my_tuple.count(1))
print(my_tuple.count(6))
print(my_tuple.count(5))
print(my_tuple.index(3))
print(my_tuple.index(5))  # index of the first 5
print(my_tuple.index(6))

# Built-in functions
print(len(my_tuple))
print(max(my_tuple))
print(min(my_tuple))

my_list = ["a", "b", "c"]
print(my_list)
print(tuple(my_list))
print(tuple("hello"))
