# Create Nested Tuple
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

from music import playlist

print(playlist)
print(playlist[0])          # first band and its songs
print(playlist[0][1])       # list of songs of the first band
print(playlist[0][1][0])    # first song (number, name)
print(playlist[0][1][0][1]) # name of the first song: Somewhere Now
print(playlist[1][1][0][1]) # first song of the second band: Battery
print(playlist[2][1][0][1]) # first song of the third band: The Miracle (Of Joey Ramone)
