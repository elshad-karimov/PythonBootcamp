# BlackJack OOP - Game class


class Game:
    """Shows the hands and asks the player for a move."""

    def display_hands(self, player_hand, dealer_hand, show_dealer_hand):
        """Show both hands. The dealer's first card stays hidden until show_dealer_hand is True."""
        print()
        if show_dealer_hand:
            print("DEALER:", dealer_hand.get_value())
            dealer_hand.display()
        else:
            print("DEALER: ???")
            dealer_hand.display(hide_first_card=True)
        print("PLAYER:", player_hand.get_value())
        player_hand.display()

    def get_move(self, player_hand, money):
        """Ask for (H)it, (S)tand or (D)ouble down. Double down only on the first move."""
        while True:
            moves = ["(H)it", "(S)tand"]
            if len(player_hand) == 2 and money > 0:
                moves.append("(D)ouble down")
            move_prompt = ", ".join(moves) + "> "
            move = input(move_prompt).upper()
            if move in ("H", "S"):
                return move
            if move == "D" and "(D)ouble down" in moves:
                return move
