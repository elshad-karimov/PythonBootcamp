#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com





custom_dict = {
    "name" : "Elshad",
    "age" : 28,
    "city" : None
}


def remove_empty_items(p_dict):
    for key, value in list(p_dict.items()):
        if value is None:
            p_dict.pop(key)
    return p_dict

print(remove_empty_items(custom_dict))
