# Final Step - Complete Project (BlackJack)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import random
import sys

# Step 1 - Set constants
HEARTS = chr(9829)    # ♥
DIAMONDS = chr(9830)  # ♦
SPADES = chr(9824)    # ♠
CLUBS = chr(9827)     # ♣
BACKSIDE = "backside"


# Step 2 - Get the bet
def get_bet(max_bet):
    """Ask the player how much they want to bet for this round."""
    while True:
        print(f"How much do you want to bet? (1-{max_bet}, or QUIT)")
        bet = input("> ").upper().strip()
        if bet == "QUIT":
            print("Thanks for playing!")
            sys.exit()
        if not bet.isdecimal():
            continue  # the player did not enter a number, ask again
        bet = int(bet)
        if 1 <= bet <= max_bet:
            return bet


# Step 3 - Create the deck
def get_deck():
    """Return a list of (rank, suit) tuples for all 52 cards."""
    deck = []
    for suit in (HEARTS, DIAMONDS, SPADES, CLUBS):
        for rank in range(2, 11):
            deck.append((str(rank), suit))  # number cards
        for rank in ("J", "Q", "K", "A"):
            deck.append((rank, suit))       # face and ace cards
    random.shuffle(deck)
    return deck


# Step 4 - Display the cards
def display_cards(cards):
    """Display all the cards in the cards list."""
    rows = ["", "", "", "", ""]
    for card in cards:
        rows[0] += " ___  "
        if card == BACKSIDE:
            rows[1] += "|## | "
            rows[2] += "|###| "
            rows[3] += "|_##| "
        else:
            rank, suit = card
            rows[1] += "|{} | ".format(rank.ljust(2))
            rows[2] += "| {} | ".format(suit)
            rows[3] += "|_{}| ".format(rank.rjust(2, "_"))
    for row in rows:
        print(row)


# Step 5 - Get the hand value
def get_hand_value(cards):
    """Return the value of the cards. Face cards are worth 10, aces are 11 or 1."""
    value = 0
    number_of_aces = 0
    for card in cards:
        rank = card[0]
        if rank == "A":
            number_of_aces += 1
        elif rank in ("K", "Q", "J"):
            value += 10
        else:
            value += int(rank)

    value += number_of_aces  # add 1 per ace
    for i in range(number_of_aces):
        # If another 10 can be added without busting, do so (the ace counts as 11)
        if value + 10 <= 21:
            value += 10
    return value


# Step 6 - Display the hands
def display_hands(player_hand, dealer_hand, show_dealer_hand):
    """Show the player's and dealer's cards. Hide the dealer's first card if show_dealer_hand is False."""
    print()
    if show_dealer_hand:
        print("DEALER:", get_hand_value(dealer_hand))
        display_cards(dealer_hand)
    else:
        print("DEALER: ???")
        display_cards([BACKSIDE] + dealer_hand[1:])

    print("PLAYER:", get_hand_value(player_hand))
    display_cards(player_hand)


# Step 7 - Get the player's move
def get_move(player_hand, money):
    """Ask the player for their move: H for hit, S for stand, D for double down."""
    while True:
        moves = ["(H)it", "(S)tand"]
        # The player can double down only on their first move (when they have 2 cards)
        if len(player_hand) == 2 and money > 0:
            moves.append("(D)ouble down")
        move_prompt = ", ".join(moves) + "> "
        move = input(move_prompt).upper()
        if move in ("H", "S"):
            return move
        if move == "D" and "(D)ouble down" in moves:
            return move


# Main program
print("Welcome to BlackJack!")
money = 5000

while True:
    # Check if player has run out of money
    if money <= 0:
        print("It is good that you are not playing with real money.")
        print("Thanks for playing!")
        sys.exit()

    # Ask player to enter their bet
    print("Money:", money)
    bet = get_bet(money)

    # Give the dealer and the player two cards from the deck each
    deck = get_deck()
    dealer_hand = [deck.pop(), deck.pop()]
    player_hand = [deck.pop(), deck.pop()]

    # Handle player actions
    print("Bet:", bet)
    while True:  # loop until the player stands or busts
        display_hands(player_hand, dealer_hand, False)
        print()

        # Check if the player has bust
        if get_hand_value(player_hand) > 21:
            break

        # Get the player's move
        move = get_move(player_hand, money - bet)

        # Handle the player's moves
        if move == "D":
            # Increase the bet
            additional_bet = get_bet(min(bet, (money - bet)))
            bet += additional_bet
            print("Bet increased to {}.".format(bet))
            print("Bet:", bet)

        if move in ("H", "D"):
            # Get another card
            new_card = deck.pop()
            rank, suit = new_card
            print(f"You drew a {rank} of {suit}.")
            player_hand.append(new_card)

            if get_hand_value(player_hand) > 21:
                # The player has busted
                continue

        if move in ("S", "D"):
            # Stop the player's turn
            break

    # Handle the dealer's actions
    if get_hand_value(player_hand) <= 21:
        while get_hand_value(dealer_hand) < 17:
            # The dealer hits
            print("Dealer hits...")
            dealer_hand.append(deck.pop())
            display_hands(player_hand, dealer_hand, False)

            if get_hand_value(dealer_hand) > 21:
                break  # the dealer has busted
            input("Press Enter to continue...")
            print("\n\n")

    # Show the final hands
    display_hands(player_hand, dealer_hand, True)

    player_value = get_hand_value(player_hand)
    dealer_value = get_hand_value(dealer_hand)

    # Handle whether the player won, lost or tied
    if dealer_value > 21:
        print(f"Dealer busts! You win ${bet}!")
        money += bet
    elif (player_value > 21) or (player_value < dealer_value):
        print("You lost!")
        money -= bet
    elif player_value > dealer_value:
        print(f"You won ${bet}!")
        money += bet
    elif player_value == dealer_value:
        print("It's a tie, the bet is returned to you.")

    input("Press Enter to continue...")
    print("\n\n")
