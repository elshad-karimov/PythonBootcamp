# BlackJack OOP
import sys

from deck import Deck
from hand import Hand
from money import Money
from game import Game

print("Welcome to BlackJack!")
money = Money(5000)
game = Game()

while True:
    # Check if the player has run out of money
    if money.amount <= 0:
        print("You're broke!")
        print("Good thing you weren't playing with real money.")
        print("Thanks for playing!")
        sys.exit()

    # Let the player enter their bet for this round
    print("Money:", money.amount)
    bet = money.get_bet(money.amount)

    # Give the dealer and the player two cards each
    deck = Deck()
    dealer_hand = Hand()
    player_hand = Hand()
    for _ in range(2):
        dealer_hand.add_card(deck.deal())
        player_hand.add_card(deck.deal())

    # Handle player actions
    print("Bet:", bet)
    while True:
        game.display_hands(player_hand, dealer_hand, False)
        print()

        # Check if the player has bust
        if player_hand.get_value() > 21:
            break

        # Get the player's move: H, S or D
        move = game.get_move(player_hand, money.amount - bet)

        # Handle the player moves
        if move == "D":
            # Increase the bet
            additional_bet = money.get_bet(min(bet, money.amount - bet))
            bet += additional_bet
            print(f"Bet increased to {bet}.")
            print("Bet:", bet)

        if move in ("H", "D"):
            # Get another card
            new_card = deck.deal()
            print(f"You drew a {new_card.get_rank()} of {new_card.get_suit()}.")
            player_hand.add_card(new_card)
            if player_hand.get_value() > 21:
                continue

        if move in ("S", "D"):
            # Stop the player's turn
            break

    # Handle the dealer's actions
    if player_hand.get_value() <= 21:
        while dealer_hand.get_value() < 17:
            print("Dealer hits...")
            dealer_hand.add_card(deck.deal())
            game.display_hands(player_hand, dealer_hand, False)
            if dealer_hand.get_value() > 21:
                break
            input("Press Enter to continue...")
            print("\n\n")

    # Show the final hands
    game.display_hands(player_hand, dealer_hand, True)

    player_value = player_hand.get_value()
    dealer_value = dealer_hand.get_value()
    # Handle whether the player won, lost or tied
    if dealer_value > 21:
        print(f"Dealer busts! You win ${bet}!")
        money.win(bet)
    elif player_value > 21 or player_value < dealer_value:
        print("You lost!")
        money.lose(bet)
    elif player_value > dealer_value:
        print(f"You won ${bet}!")
        money.win(bet)
    elif player_value == dealer_value:
        print("It's a tie, the bet is returned to you.")

    input("Press Enter to continue...")
    print("\n\n")
