# BlackJack OOP - Money class
import sys


class Money:
    """The player's money.

    Attributes:
        amount: how much money the player has
    """

    def __init__(self, amount=5000):
        self.amount = amount

    def get_bet(self, max_bet):
        """Ask the player how much to bet (1 to max_bet). Typing QUIT ends the game."""
        while True:
            print(f"How much do you bet? (1-{max_bet}, or QUIT)")
            bet = input("> ").upper().strip()
            if bet == "QUIT":
                print("Thanks for playing!")
                sys.exit()
            if not bet.isdecimal():
                continue
            bet = int(bet)
            if 1 <= bet <= max_bet:
                return bet

    def win(self, bet):
        self.amount += bet

    def lose(self, bet):
        self.amount -= bet
