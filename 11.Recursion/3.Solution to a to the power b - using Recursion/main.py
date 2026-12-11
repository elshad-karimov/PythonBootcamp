# Solution to 'a' to the power 'b' - using Recursion

# Step 1 - Recursive case: a^b = a * a^(b-1)
# Step 2 - Base condition: b == 0 -> 1, a == 0 -> 0, b == 1 -> a
# Step 3 - Unintentional case: a and b must be integers and b must not be negative
#          (check the types first, then compare b with 0)

def power(a, b):
    if not isinstance(a, int) or not isinstance(b, int) or b < 0:
        return "not applicable"
    elif b == 0:
        return 1
    elif a == 0:
        return 0
    elif b == 1:
        return a
    else:
        result = a * power(a, b - 1)
        return result


print(power(2, 4))     # 16
print(power(4, 4))     # 256
print(power(2, -1))    # not applicable
print(power("a", 2))   # not applicable
print(power(5, 2))     # 25
