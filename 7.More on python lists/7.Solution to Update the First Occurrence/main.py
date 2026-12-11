# Solution to Update the First Occurrence
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

list1 = [10, 10, 5, 15, 50, 50, 20]

index = list1.index(50)
list1[index] = 5
print(list1)

# Bonus from the lecture: the second occurrence starts searching after the first one
# second_index = list1.index(50, index + 1)
