#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com



names_dict = {
    1 : "Elshad",
    2 : "Renad",
    3 : "Johanna",
    4 : "Appmillers"
}

def value_length(p_dict):
    output_dict = {}
    for key, value in p_dict.items():
        output_dict[key] = {}
        output_dict[key][value] = len(value)
    return output_dict

print(value_length(names_dict))
