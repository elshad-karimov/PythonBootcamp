# BlackJack OOP - Deck class
import random

from card import Card, HEARTS, DIAMONDS, SPADES, CLUBS


class Deck:
    """A shuffled deck of 52 cards.

    Attributes:
        cards: list of Card objects (all suits and ranks)
    """

    def __init__(self):
        self.cards = []
        for suit in (HEARTS, DIAMONDS, SPADES, CLUBS):
            for rank in range(2, 11):
                self.cards.append(Card(str(rank), suit))
            for rank in ("J", "Q", "K", "A"):
                self.cards.append(Card(rank, suit))
        random.shuffle(self.cards)

    def deal(self):
        """Remove the top card from the deck and return it."""
        return self.cards.pop()
