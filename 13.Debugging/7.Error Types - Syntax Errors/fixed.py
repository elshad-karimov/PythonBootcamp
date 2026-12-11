# Error Types - Syntax Errors - fixed
# 1) int is a function: call it with parentheses -> int(99)
# 2) In Python 3 print is a function -> print("Hello World")
# 3) The closing quote was in the wrong place -> print("test")
age = int(99)
print(age)
print("Hello World")
print("test")

# Brackets must match: my_list = [1, 2, 3, 4)  -> SyntaxError
my_list = [1, 2, 3, 4]
print(my_list)
