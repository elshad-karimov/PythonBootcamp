# Identify the Problem (Error) - fixed
# range() leaves out the upper bound, so the loop stopped at n - 1. Use n + 1.

def my_function(n):
    for i in range(1, n + 1):
        if i == n:
            print("You have reached the end")


my_function(20)
