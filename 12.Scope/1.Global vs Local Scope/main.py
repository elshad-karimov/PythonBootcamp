# Global vs Local Scope - Python Programming

score = 0


def increase_score():
    score = 1
    print(f"score inside function: {score}")


increase_score()
print(f"score outside function: {score}")   # still 0: the score inside the function is a different, local variable


# Local Scope
def change_color():
    color = "red"
    print(color)


change_color()
# print(color)   # NameError: name 'color' is not defined (color only exists inside change_color)


# Global Scope
player_score = 0


def game():
    def change_color():
        color = "red"
        print(player_score)   # global variables can be used inside functions, however deep they are nested

    change_color()


# change_color() defined inside game() is only available inside game()
game()
