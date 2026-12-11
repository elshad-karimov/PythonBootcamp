# Analyse Each Line - fixed
# 62 was caught by neither condition. Add an equal sign (age <= 62, or age >= 62 in the elif).

def retirement(age):
    if age > 50 and age <= 62:
        print("You are eligible for retirement")
    elif age > 62:
        print("You are already retired")


retirement(51)
retirement(63)
retirement(62)
