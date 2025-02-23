#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

try:
    salary = int(input("What is your salary? "))
except:
    print("There was an error!")
else:
    if salary > 2000:
        print("You are eligible!")
    else:
        print("You are not eligible!")
finally:
    print("Thanks for using our calculcator!")