# Using print() in Debugging - fixed
# The print() calls narrow the bug down to one line: "width == ..." compares instead of assigning.

height = 0
width = 0
print(f"Initial height: {height}")
print(f"Initial width: {width}")

height = int(input("Height: "))
print(f"After update height: {height}")

width = int(input("Width: "))   # = (assignment), not == (comparison)
print(f"After update width: {width}")

area = height * width
print(f"Area: {area}")
