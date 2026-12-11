# Debugger Tools
# Bug: should return ['Hearts', 'Diamonds', 'Spades', 'Clubs'] but returns ['Clubs'].
# Paste this code into https://pythontutor.com, click "Visualize Execution" and put a
# breakpoint on the append line to watch result_list.

cards = ["Heart", "Diamond", "Spade", "Club"]


def custom_function(a_list):
    result_list = []
    for item in a_list:
        new_item = item + "s"
    result_list.append(new_item)
    return result_list


print(custom_function(cards))
