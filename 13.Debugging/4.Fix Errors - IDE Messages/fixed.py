# Fix Errors - IDE Messages - fixed

def retirement(age):
    if age > 50 and age <= 62:
        print(f"Your age {age} eligible for retirement")   # indented + f-string
    elif age > 62:
        print("You are already retired")


age = int(input("Enter your age: "))   # input() returns a string, convert it to int
retirement(age)
