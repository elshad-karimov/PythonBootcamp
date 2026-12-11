# bext Module in Python
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

# Install once with:  pip install bext
import bext

# fg() sets the foreground color (the color of the text)
bext.fg("red")
print("This text is in red")

bext.fg("green")
print("This text is in green")

# bg() sets the background color
bext.bg("red")
print("This text is green on a red background")

# Go back to normal colors
bext.fg("reset")
bext.bg("reset")

# size() returns the size of the terminal as a tuple (width, height)
width, height = bext.size()
print("Terminal size:", width, height)

# clear() clears the screen and goto(x, y) moves the cursor
input("Press Enter to clear the screen...")
bext.clear()
bext.goto(10, 5)
print("Printed at x=10, y=5")
