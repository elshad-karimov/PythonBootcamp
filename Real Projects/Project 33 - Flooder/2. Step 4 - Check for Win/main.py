# Step 4 - Check for Win (final Flooder game)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

# Install bext once with:  pip install bext
import random
import sys
import bext

# Step 1 - Set the constants
BOARD_WIDTH = 16
BOARD_HEIGHT = 14
MOVES_PER_GAME = 20

# Special characters (Unicode)
BLOCK = chr(9608)       # █
LEFTRIGHT = chr(9472)   # ─
UPDOWN = chr(9474)      # │
DOWNRIGHT = chr(9484)   # ┌
DOWNLEFT = chr(9488)    # ┐
UPRIGHT = chr(9492)     # └
UPLEFT = chr(9496)      # ┘

TILE_TYPES = (0, 1, 2, 3, 4, 5)
COLORS_MAP = {0: "red", 1: "green", 2: "blue", 3: "yellow", 4: "cyan", 5: "purple"}


# Step 2 - Create and display the board
def get_new_board():
    """Return a dictionary of a new Flooder board."""
    board = {}
    # Create random colors for the board
    for x in range(BOARD_WIDTH):
        for y in range(BOARD_HEIGHT):
            board[(x, y)] = random.choice(TILE_TYPES)

    # Make several tiles the same as their neighbor (this creates groups of the same color)
    for i in range(BOARD_WIDTH * BOARD_HEIGHT):
        x = random.randint(0, BOARD_WIDTH - 2)
        y = random.randint(0, BOARD_HEIGHT - 1)
        board[(x + 1, y)] = board[(x, y)]
    return board


def display_board(board):
    """Display the board on the screen."""
    bext.fg("white")
    # Top edge of the board
    print(DOWNRIGHT + (LEFTRIGHT * BOARD_WIDTH) + DOWNLEFT)

    for y in range(BOARD_HEIGHT):
        bext.fg("white")
        if y == 0:
            print(">", end="")  # the first row starts with ">" (the starting tile)
        else:
            print(UPDOWN, end="")
        for x in range(BOARD_WIDTH):
            bext.fg(COLORS_MAP[board[(x, y)]])
            print(BLOCK, end="")
        bext.fg("white")
        print(UPDOWN)

    # Bottom edge of the board
    print(UPRIGHT + (LEFTRIGHT * BOARD_WIDTH) + UPLEFT)


def ask_for_player_move():
    """Let the player select a color to paint the top left tile."""
    while True:
        bext.fg("white")
        print("Choose one of ", end="")
        bext.fg("red")
        print("(R)ed ", end="")
        bext.fg("green")
        print("(G)reen ", end="")
        bext.fg("blue")
        print("(B)lue ", end="")
        bext.fg("yellow")
        print("(Y)ellow ", end="")
        bext.fg("cyan")
        print("(C)yan ", end="")
        bext.fg("purple")
        print("(P)urple ", end="")
        bext.fg("white")
        print("or QUIT:")
        response = input("> ").upper()
        if response == "QUIT":
            print("Thanks for playing!")
            sys.exit()
        if response in ("R", "G", "B", "Y", "C", "P"):
            # Return the tile type number based on the response
            return {"R": 0, "G": 1, "B": 2, "Y": 3, "C": 4, "P": 5}[response]
        print("Enter the first letter of a color or QUIT.")


# Step 3 - Change the tiles (recursion)
def change_tile(tile_type, board, x, y, char_to_change=None):
    """Change the color of a tile using the flood fill algorithm (recursion)."""
    if x == 0 and y == 0:
        char_to_change = board[(x, y)]
        if tile_type == char_to_change:
            return  # Base case: the player chose the color the tile already has

    board[(x, y)] = tile_type

    # Recursive case: change the neighbor tiles that have the old color
    if x > 0 and board[(x - 1, y)] == char_to_change:
        change_tile(tile_type, board, x - 1, y, char_to_change)
    if y > 0 and board[(x, y - 1)] == char_to_change:
        change_tile(tile_type, board, x, y - 1, char_to_change)
    if x < BOARD_WIDTH - 1 and board[(x + 1, y)] == char_to_change:
        change_tile(tile_type, board, x + 1, y, char_to_change)
    if y < BOARD_HEIGHT - 1 and board[(x, y + 1)] == char_to_change:
        change_tile(tile_type, board, x, y + 1, char_to_change)


# Step 4 - Check for win
def has_won(board):
    """Return True if the entire board is one color."""
    tile = board[(0, 0)]
    for x in range(BOARD_WIDTH):
        for y in range(BOARD_HEIGHT):
            if board[(x, y)] != tile:
                return False
    return True


# Main program
bext.bg("black")
bext.fg("white")
bext.clear()
print("Welcome to Flooder game!")
print("Make the whole board one color in less than", MOVES_PER_GAME, "moves.")
print("Each move changes the color of the top left tile and every tile connected to it.")
input("Press Enter to begin...")

new_board = get_new_board()
moves_left = MOVES_PER_GAME

while True:
    display_board(new_board)
    print("Moves left:", moves_left)
    player_move = ask_for_player_move()
    change_tile(player_move, new_board, 0, 0)
    moves_left -= 1

    if has_won(new_board):
        display_board(new_board)
        print("You have won!")
        break
    elif moves_left == 0:
        display_board(new_board)
        print("You have run out of moves!")
        break
