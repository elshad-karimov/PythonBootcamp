# Solution to Sum of List using Recursion (official Udemy solution)

def sum_list(num_List):
    if len(num_List) == 1:
        return num_List[0]
    else:
        return num_List[0] + sum_list(num_List[1:])


print(sum_list([1, 2, 3, 4, 5]))
