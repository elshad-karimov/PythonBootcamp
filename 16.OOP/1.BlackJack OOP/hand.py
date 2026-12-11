# BlackJack OOP - Hand class
from card import BACKSIDE


class Hand:
    """The cards a player (or the dealer) is holding.

    Attributes:
        cards: list of Card objects in the hand
    """

    def __init__(self):
        self.cards = []

    def add_card(self, card):
        """Add a Card to the hand."""
        self.cards.append(card)

    def get_value(self):
        """Return the value of the hand. Face cards are 10, aces are 1 or 11."""
        value = 0
        number_of_aces = 0
        for card in self.cards:
            rank = card.get_rank()
            if rank == "A":
                number_of_aces += 1
            elif rank in ("K", "Q", "J"):
                value += 10
            else:
                value += int(rank)
        value += number_of_aces
        for _ in range(number_of_aces):
            if value + 10 <= 21:
                value += 10
        return value

    def display(self, hide_first_card=False):
        """Print the cards side by side. The first card can be shown face down."""
        rows = ["", "", "", "", ""]
        for i, card in enumerate(self.cards):
            rows[0] += " ___  "
            if i == 0 and hide_first_card:
                rows[1] += "|## | "
                rows[2] += "|###| "
                rows[3] += "|_##| "
            else:
                rank, suit = card.get_rank(), card.get_suit()
                rows[1] += f"|{rank.ljust(2)} | "
                rows[2] += f"| {suit} | "
                rows[3] += f"|_{rank.rjust(2, '_')}| "
        for row in rows:
            print(row)

    def __len__(self):
        return len(self.cards)


