#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com


custom_list = [10, 44, 57, 99, 11, 33, 84]
element = custom_list.pop(4)
custom_list.insert(2, element)
custom_list.append(element)
print(custom_list)