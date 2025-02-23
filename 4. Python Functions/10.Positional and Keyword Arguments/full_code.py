#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

def greet():
    print("Hello Elshad")
    print("How are you Elshad?")

# greet()
# Function with input

def greet_with_name(name):
    print(f"Hello {name}")
    print(f"How are you {name}")

# greet_with_name("Edy")

def greet_withNC(name, city):
    print(f"Hello {name}")
    print(f"What is weather like in {city}")

greet_withNC(city = "London", name = "Elshad" )