# Searching in Tuple

my_tuple = (1, 2, 3, 4, 5, 6, 7)

# 1. in operator: True or False
print(1 in my_tuple)
print(10 in my_tuple)
check = 5 in my_tuple
print(check)


# 2. Linear search: returns the index of the item
def search_tuple(p_tuple, p_item):
    for index, value in enumerate(p_tuple):
        if value == p_item:
            return index
    return "The item does not exist"


result = search_tuple(my_tuple, 5)
print(result)
print(search_tuple(my_tuple, 7))
print(search_tuple(my_tuple, 8))
