# How to Encrypt Data?
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


def encrypt(p_message, p_shift_number):
    cipher_message = ""
    for char in p_message:
        position = alphabet.index(char)
        new_position = position + p_shift_number
        new_character = alphabet[new_position]
        cipher_message += new_character
    return f"The encoded message is {cipher_message}"


message = input("Enter your message:\n").upper()
shift_number = int(input("Enter the shift number:\n"))

encoded_message = encrypt(message, shift_number)
print(encoded_message)

# Note: this version still has bugs (letters near Z, big shift numbers, spaces).
# They are fixed in solution.py.
