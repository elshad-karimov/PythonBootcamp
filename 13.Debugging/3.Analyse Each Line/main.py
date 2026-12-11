# Analyse Each Line
# Bug: for age 62 nothing is printed.

def retirement(age):
    if age > 50 and age < 62:
        print("You are eligible for retirement")
    elif age > 62:
        print("You are already retired")


retirement(51)
retirement(63)
retirement(62)
