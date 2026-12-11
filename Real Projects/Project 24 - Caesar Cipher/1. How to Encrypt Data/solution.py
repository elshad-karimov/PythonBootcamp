# How to Encrypt Data? (debugged solution)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


def encrypt(p_message, p_shift_number):
    cipher_message = ""
    for char in p_message:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = position + p_shift_number
            # Bug fix 1: loop back to the start of the alphabet (works for any shift number)
            while new_position > 25:
                new_position = new_position - 26
            new_character = alphabet[new_position]
            cipher_message += new_character
        else:
            # Bug fix 2: keep spaces and special characters as they are
            cipher_message += char
    return f"The encoded message is {cipher_message}"


message = input("Enter your message:\n").upper()
shift_number = int(input("Enter the shift number:\n"))

encoded_message = encrypt(message, shift_number)
print(encoded_message)
