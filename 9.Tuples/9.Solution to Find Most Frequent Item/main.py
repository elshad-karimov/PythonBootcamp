# Solution to Find Most Frequent Item

def most_frequent(p_tuple):
    max_count = 0
    item = p_tuple[0]
    for value in p_tuple:
        current_item_count = p_tuple.count(value)
        if current_item_count > max_count:
            max_count = current_item_count
            item = value
    return (item, max_count)
    # more readable option:
    # return {"item": item, "frequency": max_count}


my_tuple = ("a", "b", "c", "d", "e", "a", "c", "e", "b", "e", "c", "a", "f", "e", "r")
print(most_frequent(my_tuple))
