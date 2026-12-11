# What is a Tuple?

# A tuple is declared with round brackets, items separated by commas
my_tuple = (1, 2, 3, 4)
print(my_tuple)

# Parentheses are optional when you declare a tuple
my_tuple = 1, 2, 3, 4
print(my_tuple)

# print() sees four separate arguments here...
print(1, 2, 3, 4)
# ...so to print a tuple literal you must use parentheses
print((1, 2, 3, 4))

# One element in parentheses is NOT a tuple
my_tuple = (1)
print(my_tuple)
print(type(my_tuple))

# Add a comma after the element to make a one-element tuple
my_tuple = (1,)
print(my_tuple)
print(type(my_tuple))

# Empty tuple
my_tuple = ()
print(my_tuple)
print(type(my_tuple))

# tuple() function: each character of a string becomes an element
my_tuple = tuple("hello")
print(my_tuple)

# tuple() from a list
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)
print(my_tuple)
