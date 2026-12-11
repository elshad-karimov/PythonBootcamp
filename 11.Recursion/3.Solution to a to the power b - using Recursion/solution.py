# Solution to 'a' to the power 'b' - using Recursion (official Udemy solution)

def power(a,b):
    if b < 0 or not isinstance(a, int) or not isinstance(b, int):
        return "not applicable"
    elif b == 0:
        return 1
    elif a == 0:
        return 0
    elif b == 1:
        return a
    else:
        return a*power(a,b-1)


print(power(2, 4))
