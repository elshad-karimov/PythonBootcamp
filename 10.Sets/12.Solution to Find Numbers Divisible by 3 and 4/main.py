# Solution to Find Numbers Divisible by 3 and 4

# range() with a step gives the multiples of a number
for number in range(0, 11, 3):
    print(number)

set1 = set(range(0, 11, 3))
set2 = set(range(0, 11, 4))
print(set1)
print(set2)


def divisible_by_3and4(n):
    set1 = set(range(0, n, 3))
    set2 = set(range(0, n, 4))
    set3 = set1.intersection(set2)
    return set3


print(divisible_by_3and4(100))


# The same idea for any two numbers
def divisible_by(n, num1, num2):
    set1 = set(range(0, n, num1))
    set2 = set(range(0, n, num2))
    set3 = set1.intersection(set2)
    return set3


print(divisible_by(100, 6, 7))
print(divisible_by(100, 5, 9))
