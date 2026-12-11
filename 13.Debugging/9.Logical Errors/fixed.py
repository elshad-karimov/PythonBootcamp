# Logical Errors - fixed

# Product of numbers from 1 to 9: start the product at 1 and the range at 1
product = 1
for i in range(1, 10):
    product = product * i
print(product)

# Sum of the squares of numbers from 1 to 9: the sum must be inside the loop
sum_squares = 0
for i in range(10):
    square = i ** 2
    sum_squares += square
print(sum_squares)

# Sum of numbers from 1 to 9: use the right variable (nums, not num)
nums = 0
for num in range(10):
    nums += num
print(nums)
