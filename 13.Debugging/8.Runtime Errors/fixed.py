# Runtime Errors - fixed
x = input("Enter a value for x: ")
print(int(x))      # SyntaxError fixed: the closing bracket of print() was missing
x = int(x)         # TypeError fixed: x was still a string, save the int back into x
print(type(x))
print(x + 3)

# Concatenate instead of add: print(str(x) + "3")
# Other runtime errors from the lecture:
# print(x / 0)   # ZeroDivisionError: division by zero
# print(y)       # NameError: name 'y' is not defined
