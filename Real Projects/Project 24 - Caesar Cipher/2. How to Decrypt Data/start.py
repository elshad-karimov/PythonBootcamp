# How to Decrypt Data? (starter code)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

# TODO: create a decrypt function which takes two parameters: message and shift number.
# Shift each letter of the message backwards in the alphabet by the shift number
# and return the decrypted text.

cipher_message = input("Enter your message:\n").upper()
shift_number = int(input("Enter the shift number:\n"))
