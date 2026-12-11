# Solution to Area of Circle
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import math

radius = int(input("Enter Radius:"))
area = round(radius ** 2 * math.pi, 2)
# Same result with the built-in pow() function:
# area = round(pow(radius, 2) * math.pi, 2)
print(f"The area of circle is: {area}")
