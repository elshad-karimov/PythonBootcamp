# Handling the Errors

def square(num):
    try:
        print("print from try")
        square = num * num
        print(square)
        custom_dict = {1: 1, 2: 2}
        print(custom_dict[num])
    except TypeError:
        print("print from except")
    except KeyError as error_message:
        print(f"The key {error_message} does not exist in this dictionary")
    else:
        print("print from else", square * square)
    finally:
        print("The execution is finished")


number = int(input("Enter a number: "))
square(number)
