## Project 22 - Find the Golden Star

# Instructions

Write a program which automatically places a golden star ⭐️ in a random place on a map, and you try to find it by marking a spot with an X ❌.

The starting code has a variable called `map1` which contains a nested list (a list of lists) and a `print_map()` function which prints the nested list like a map with row and column numbers:

```
      1    2    3
1   ⬜️   ⬜️   ⬜️
2   ⬜️   ⬜️   ⬜️
3   ⬜️   ⬜️   ⬜️
```

1. Use the `random` module to place the golden star in a random cell of `map1`.
2. Ask the user where the golden star is. The user types a two-digit number: the first digit is the row number and the second digit is the column number (e.g. `32` = third row, second column).
3. If the guess is correct, print `Congratulations !!! You have found the Golden STAR!`.
4. Otherwise, mark the user's spot with ❌, print `Unfortunately, you couldn't find it.` and print the map so the user can see where the star was.

Hints:
- List indexes start from 0, but the user counts from 1, so subtract 1 from the user's numbers.
- `map` is a built-in function in Python, so we call our variable `map1`.

# Example
```
What do you think: where is the Golden Star in the map? 23
Unfortunately, you couldn't find it.
      1    2    3
1   ⬜️   ⬜️   ⬜️
2   ⬜️   ⬜️   ❌
3   ⬜️   ⭐️   ⬜️
```
