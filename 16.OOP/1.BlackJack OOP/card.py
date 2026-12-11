# BlackJack OOP - Card class

HEARTS = chr(9829)    # ♥
DIAMONDS = chr(9830)  # ♦
SPADES = chr(9824)    # ♠
CLUBS = chr(9827)     # ♣
BACKSIDE = "backside"


class Card:
    """One playing card.

    Attributes:
        suit: the suit of the card, e.g. '♥'
        rank: '2' to '10', 'J', 'Q', 'K' or 'A'
    """

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def get_rank(self):
        """Return the rank of the card."""
        return self.rank

    def get_suit(self):
        """Return the suit of the card."""
        return self.suit
