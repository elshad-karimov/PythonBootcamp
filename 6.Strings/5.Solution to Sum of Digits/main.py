#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com


number = input("Enter an integer number: ")
sum_digits = 0
for num in number:
    sum_digits += int(num)

print(sum_digits)