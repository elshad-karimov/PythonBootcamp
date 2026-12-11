# Adding Members to Set

# A confusing way to make an empty set (shown only so you recognise it)
my_set = {*""}
print(type(my_set))

# The standard way
my_set = set()
my_set.add(4)
my_set.add(5)
my_set.add(4)  # duplicate: nothing is added
print(my_set)

# Ask the user until we have 5 unique values
my_set = set()
while len(my_set) < 5:
    element = input("Please enter value: ")
    my_set.add(element)
print(my_set)
