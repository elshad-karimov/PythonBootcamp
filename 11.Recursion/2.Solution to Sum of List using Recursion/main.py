# Solution to Sum of List using Recursion

# Step 1 - Recursive case: sum(list) = list[0] + sum(list[1:])
# Step 2 - Base condition: when the list has only one element, return it
# Step 3 - Unintentional case: the parameter must be a list, otherwise return -1

def sum_list(p_list):
    if not isinstance(p_list, list):
        return -1
    elif len(p_list) == 1:
        return p_list[0]
    else:
        total = p_list[0] + sum_list(p_list[1:])
        return total


my_list = [1, 2, 3, 4, 5]
print(my_list[1:])      # slicing removes the first element: [2, 3, 4, 5]
print(sum_list(my_list))  # 15
print(sum_list(12))       # -1
print(sum_list((1, 2, 3)))  # -1 (tuple is not a list)
