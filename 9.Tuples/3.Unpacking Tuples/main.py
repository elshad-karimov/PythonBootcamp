# Unpacking Tuples

# Chain assignment: all variables are bound to the same value
a = b = c = d = 20
# same as:
# a = 20
# b = 20
# c = 20
# d = 20
print(b)
print(c)

# Unpacking tuple
x, y, z = (10, 20, 30)
print(x)
print(y)
print(z)

my_tuple = (10, 20, 30, 40)
print(my_tuple)
x, y, z, w = my_tuple
print(x)
print(y)
print(z)
print(w)

# Unpacking list
my_list = [40, 50, 60]
a, b, c = my_list
print(a)
print(b)
print(c)

# A list can change before you unpack it. Uncomment the next lines to see
# ValueError: too many values to unpack (expected 3)
# my_list.append(70)
# print(my_list)
# a, b, c = my_list
