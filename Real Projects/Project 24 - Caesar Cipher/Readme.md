# Project 24 - Cryptography with Python: Caesar Cipher

## Instruction

The Caesar cipher hides a message by shifting every letter of the alphabet by a fixed number (the shift number).
With a shift of 2, `A` becomes `C`, `B` becomes `D`, and so on. Letters near the end loop back to the start (`Z` with shift 5 becomes `E`).

1. Create an `encrypt` function which takes two parameters, message and shift number. Shift each letter of the message forwards in the alphabet by the shift number and return the encrypted text.
2. Create a `decrypt` function which takes the same two parameters. Shift each letter backwards and return the decrypted text.
3. Make sure both functions work for any shift number (even 100) and keep spaces and special characters as they are.
4. Put everything together: print the logo, ask the user to type `E` to encrypt or `D` to decrypt, ask for the message and the shift number, and keep asking until the user types `N`.
5. Optimize: combine the repeated code of `encrypt` and `decrypt` into one `caesar_cipher` function.

## Folders

| Folder | What it has |
|---|---|
| `1. How to Encrypt Data` | `start.py` (starter), `full_code.py` (code from the lecture), `solution.py` (after debugging) |
| `2. How to Decrypt Data` | `start.py`, `full_code.py`, `solution.py` (after debugging) |
| `3. Putting Encrypt and Decrypt Together` | `main.py`, `logo.py` |
| `4. Solution - Encrypt, Decrypt and Optimize` | final optimized `main.py`, `logo.py` |

## Sample Output

```
Type 'E' to encrypt, type 'D' to decrypt:
E
Enter your message:
hello
Enter the shift number:
2
Here is the encoded result: JGNNQ
Type 'Y' if you want to continue. Otherwise type 'N'
N
See you next time
```
