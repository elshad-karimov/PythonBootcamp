# Traverse Tuple - Enumerate()

my_tuple = ("1", "2", "3")

# Simple loop through a tuple
for value in my_tuple:
    print(value)

# 1. Keep our own index variable (don't forget to update it!)
index = 0
for value in my_tuple:
    print(index, value)
    index += 1

# 2. range() with len() creates the index for us
for index in range(len(my_tuple)):
    value = my_tuple[index]
    print(index, value)

# 3. enumerate() gives us the counter and the value at the same time
for index, value in enumerate(my_tuple):
    print(index, value)

# enumerate() works with lists too
my_list = [10, 20, 30, 40]
for index, value in enumerate(my_list):
    print(index, value)

# start argument changes only the counter, not the tuple's indexes
for index, value in enumerate(my_tuple, start=1):
    print(index, value)
    # print(my_tuple[index])  # IndexError: tuple index out of range on the last item

print(my_tuple[1])

# Why is enumerate() in the tuple section? It returns tuples (index, value)
# and the for loop unpacks each one.
a, b, c = enumerate(my_tuple)
print(a)
print(b)
print(c)
