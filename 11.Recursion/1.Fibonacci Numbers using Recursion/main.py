# Fibonacci Numbers using Recursion

# Step 1 - Recursive case: F(n) = F(n-1) + F(n-2)
# Step 2 - Base condition: F(0) = 0 and F(1) = 1
# Step 3 - Unintentional case: n must be a positive integer (no negative or decimal numbers)

def fibonacci(n):
    assert n >= 0 and int(n) == n, 'Fibonacci number cannot be negative number or non integer.'
    if n in [0, 1]:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(5))   # 5
print(fibonacci(6))   # 8
print(fibonacci(7))   # 13

# Try these to see the assertion error from Step 3:
# print(fibonacci(-1))
# print(fibonacci(1.5))
