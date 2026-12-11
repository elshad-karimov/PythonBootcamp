# Raise Your Own Exceptions

# Part 1 - raise inside finally: the program always crashes with our own message
# def square(num):
#     try:
#         print(num * num)
#     except TypeError:
#         print("print from except")
#     finally:
#         raise TypeError("This is the error that I've created")
#
# square(int(input("Enter a number: ")))

# Part 2 - weekly pay: working hours cannot be more than 40
working_hours = float(input("Working hours: "))
rate = float(input("Rate per hour: "))
if working_hours > 40:
    raise ValueError("Working hours cannot be more than 40 weekly")
total_pay = working_hours * rate
print(f"Total pay: {total_pay}")
