# Reproduce the Bug - fixed
# randint() includes both end points and list indexes start at 0, so pick from 0 to 3.

from random import randint

cards = ["Heart", "Diamond", "Spade", "Club"]


def custom_function():
    random_card = randint(0, 3)
    print(cards[random_card])


custom_function()
