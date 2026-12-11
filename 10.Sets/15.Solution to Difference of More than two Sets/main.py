# Solution to Difference of More than two Sets

a = {1, 2, 3, 40, 50, 300, 400}
b = {10, 20, 30, 40, 300}
c = {100, 200, 300, 400}

# Step by step
difference_a_b = a.difference(b)
difference_a_b_c = difference_a_b.difference(c)
print(difference_a_b)
print(difference_a_b_c)

# Shorter: pass several sets to difference()
difference_abc = a.difference(b, c)
print(difference_abc)

# Minus operator
print(a - b - c)

# The order matters
print(c - b - a)
