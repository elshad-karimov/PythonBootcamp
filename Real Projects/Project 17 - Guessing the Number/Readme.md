## Project 17 - Guessing the Number

# Instructions

Create a program which generates a random number, unknown to the user, between a lower bound and an upper bound given by the user. The user has to guess the number. If the guess is wrong, the program says whether it was too high or too small.

1. Ask the user for the lower and upper bound.
2. Calculate the number of chances from the bounds.
3. Inside a loop, ask the user to guess the number as many times as the number of chances.
4. If the guess is greater than the generated number, print `You guessed too high!`. If it is smaller, print `You guessed too small!`.
5. If the guess matches, print `Congratulations you did it in <count> try` and stop.
6. If all chances are used up, print the number and `Better Luck Next time!`.

Hint: the number of chances can be calculated with the `math` module:

```python
number_of_chances = int(math.log(upper - lower + 1, 2))
```

Use the new line character `\n` and the tab character `\t` to format the messages.

# Example
```
Enter Lower bound: 1
Enter Upper bound: 8

	You've only 3 chances to guess the integer!

Guess a number: 4
You guessed too high!
Guess a number: 1
You guessed too small!
Guess a number: 2
Congratulations you did it in 3 try
```
