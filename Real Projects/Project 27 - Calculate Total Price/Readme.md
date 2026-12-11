# Project 27 - Calculate Total Price

## Instruction

Write a program for a computer store that lets the user pick items and then calculates the total price.

1. When the program starts, it displays the list of items in the store (use the `available_parts` dictionary).
2. The program asks the user to select an item. Selecting `0` finishes the shopping.
3. Based on the selected item, the program checks if the item is in stock. If its quantity is `0`, print that it is out of stock.
4. If it is not out of stock, add the item's price to the total price and decrease its quantity in the stock by one.
5. When the user selects `0`, print the total price.

If the user selects something that is not on the list, show the list again.

## Hints

Create a dictionary for the available parts:

```python
available_parts = {"1": "computer",
                   "2": "monitor",
                   ...}
```

Create a `price_quantity` dictionary with nested dictionaries:

```python
price_quantity = {"computer": {"price": 500, "quantity": 3},
                  ...}
```

## Sample Output

```
Please add options from the list:
1: computer
2: monitor
3: keyboard
4: mouse
5: hdmi cable
6: dvd drive
0: to finish
> 1
Adding computer
> 3
Adding keyboard
> 4
mouse is out of stock
> 0
The total price is 550
```
