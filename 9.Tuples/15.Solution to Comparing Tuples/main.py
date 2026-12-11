# Solution to Comparing Tuples

# How comparison works: element by element until two elements differ
tuple1 = (0, 1, 2)
tuple2 = (0, 2, 3)
print(tuple1 > tuple2)
print(tuple1 < tuple2)


def order_words(p_text):
    words = p_text.split()
    nested_list = list()
    for word in words:
        nested_list.append((len(word), word))
    nested_list.sort()
    result = list()
    for length, word in nested_list:
        result.append(word)
    return tuple(result)


print(order_words("Python is my favorite programming language"))
