# Identify the Problem (Error)
# Bug: "You have reached the end" is never printed.

def my_function(n):
    for i in range(1, n):
        if i == n:
            print("You have reached the end")


my_function(20)
