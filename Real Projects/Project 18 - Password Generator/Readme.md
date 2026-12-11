## Project 18 - Password Generator

# Instructions

Create a program which generates a password based on user input. The initial variables are already provided:

```python
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
nums = "0123456789"
symbols = "!#$%&()*+"
```

The program should ask for the number of letters, numbers and symbols, then build a password from random characters.

Hint: use the `choice()` function from the `random` module to select a random character from `letters`, `nums` or `symbols`.

Bonus: the basic password always has letters first, then numbers, then symbols. Convert it to a list, mix it with `random.shuffle()` and join it back into a string to get an advanced password.

# Example
```
How many letters do you want in your password?
8
How many numbers do you want in your password?
2
How many symbols do you want in your password?
2
Your password is: hXbQaTzK47$*
Your advanced password is: X$bz4QK*hT7a
```
