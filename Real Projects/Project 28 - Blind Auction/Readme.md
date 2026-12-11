# Project 28 - Blind Auction Program

## Instruction

In a blind (secret) auction nobody can see the other bids. Read more: https://en.wikipedia.org/wiki/First-price_sealed-bid_auction

1. Print the logo from `ascii_art.py`.
2. Ask the bidder for their name.
3. Ask for their bid.
4. Save the name and the bid in a dictionary.
5. Ask if there are other bidders. If yes, clear the screen and ask the next bidder.
6. When there are no more bidders, find the highest bid and print the winner.

## Hint

Create a dictionary where the keys are the bidders' names and the values are their bids.

## Sample Output

```
What is your name?: Elshad
What is your bid amount?: $100
Are there any other bidders? (Y/N) Y
...
Are there any other bidders? (Y/N) N
The winner is Eddie with a bid of $200
```

## Folders

| Folder | What it has |
|---|---|
| `1. Blind Auction Implementation` | `start.py`, `full_code.py` (collecting the bids), `ascii_art.py` |
| `2. Blind Auction Bug Fix` | `main.py` (with the `find_highest_amount` function and the bug), `fixed.py` (bid converted with `int()`), `ascii_art.py` |
