# Project 33 - Flooder Game

## Instruction

Flooder is a strategy game. The board is a grid of colored squares. Each move fills the top left square, and every square of the same color connected to it, with the color you choose. Make the whole board one color in 20 moves or fewer.

1. Set the constants and create a random board.
2. Display the board with colors.
3. Ask the player for a color and change the tiles with a recursive flood fill function.
4. Check for a win (the whole board is one color) or for running out of moves.

## Setup

The game uses the free `bext` module for colors in the terminal. Replit installed it automatically. On your computer run once:

```
pip install bext
```

## Folders

| Folder | What it has |
|---|---|
| `1. bext Module in Python` | `start.py`, `main.py` (trying `fg`, `bg`, `size`, `clear`, `goto`) |
| `2. Step 4 - Check for Win` | final game `main.py` |
