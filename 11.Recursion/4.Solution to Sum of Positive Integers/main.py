# Solution to Sum of Positive Integers

# Step 1 - Recursive case: sum_positive(n) = n + sum_positive(n - 2)
# Step 2 - Base condition: when n < 1, return 0
# Step 3 - Unintentional case: n must be an integer, otherwise return -1

def sum_positive(n):
    if not isinstance(n, int):
        return -1
    elif n < 1:
        return 0
    else:
        result = n + sum_positive(n - 2)
        return result


print(sum_positive(10))    # 30
print(sum_positive("a"))   # -1
print(sum_positive(-10))   # 0
print(sum_positive(100))   # 2550
