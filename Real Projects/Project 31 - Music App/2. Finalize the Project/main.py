# Finalize the Project (final Music App)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

from ascii_art import logo
from music import playlist


def print_playlist():
    for band_number, band in enumerate(playlist, start=1):
        print(f"{band_number}. {band[0]}")
        for song_number, song_name in band[1]:
            print(f"    {song_number}. {song_name}")


def print_song(p_b_number, p_s_number):
    band_name = playlist[p_b_number - 1][0]
    song_name = playlist[p_b_number - 1][1][p_s_number - 1][1]
    print(f"{band_name} - {song_name} is playing now")


print(logo)

while True:
    print_playlist()
    choice = input("Select a song to play using numbers (band:song, e.g. 1:2): ")
    band_number, song_number = choice.split(":")
    band_number = int(band_number)
    song_number = int(song_number)
    print_song(band_number, song_number)

    change = input("\nPress C to change the song or any key to quit the app: ")
    if change == "C":
        continue
    else:
        break

print("Goodbye")
