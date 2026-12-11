# Convert Tuple to Dictionary Solution

def convert_to_dict(tup):
    result_dict = {}
    for x, y in tup:
        result_dict.setdefault(x, y)
    return result_dict


tuple_list = [("one", 1), ("two", 2), ("three", 3), ("four", 4)]
print(convert_to_dict(tuple_list))
