# Logical Errors
# The code runs without an error message, but every result is wrong.

# Product of numbers from 1 to 9
product = 0
for i in range(10):
    product = product * i
print(product)

# Sum of the squares of numbers from 1 to 9
sum_squares = 0
for i in range(10):
    square = i ** 2
sum_squares += square
print(sum_squares)

# Sum of numbers from 1 to 9
nums = 0
for num in range(10):
    num += num
print(nums)
