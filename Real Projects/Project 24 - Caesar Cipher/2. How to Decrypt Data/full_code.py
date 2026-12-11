# How to Decrypt Data?
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


def decrypt(p_message, p_shift_number):
    message = ""
    for char in p_message:
        position = alphabet.index(char)
        old_position = position - p_shift_number
        letter = alphabet[old_position]
        message += letter
    return f"The decoded message is {message}"


cipher_message = input("Enter your message:\n").upper()
shift_number = int(input("Enter the shift number:\n"))

decoded_message = decrypt(cipher_message, shift_number)
print(decoded_message)

# Note: this version still has bugs (spaces and shift numbers bigger than 25).
# They are fixed in solution.py.
