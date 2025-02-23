my_dict = {
    "name": "Edy",
    "age":30, 
    "salary": 5000, 
    "city": "London"
}

my_dict["address"] = my_dict.pop("city")
print(my_dict)