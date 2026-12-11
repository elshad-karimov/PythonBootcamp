# Fix Errors - IDE Messages
# Bugs: 1) IndentationError: expected an indented block
#       2) TypeError: '>' not supported between instances of 'str' and 'int'
#       3) prints {age} instead of the age (missing f before the string)

def retirement(age):
    if age > 50 and age <= 62:
    print("Your age {age} eligible for retirement")
    elif age > 62:
        print("You are already retired")


age = input("Enter your age: ")
retirement(age)
