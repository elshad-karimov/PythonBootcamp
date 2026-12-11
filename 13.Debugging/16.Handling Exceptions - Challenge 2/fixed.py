# Handling Exceptions - Challenge 2 (Music App, exceptions handled)
from music import playlist
from art import logo


def print_playlist():
    for band_index, band in enumerate(playlist):
        print(f"{band_index + 1}. {band[0]}")
        for song in band[1]:
            print(f"    {band_index + 1}:{song[0]} {song[1]}")


def print_song(b_number, s_number):
    try:
        band_name = playlist[b_number - 1][0]
        song_name = playlist[b_number - 1][1][s_number - 1][1]
    except IndexError:
        print("This song does not exist in playlist")
    else:
        print(f"{band_name} - {song_name} is playing now")


print(logo)
while True:
    print_playlist()
    current_play = input("\nSelect a song to play using number (e.g. 1:2): ")
    try:
        band_number = int(current_play.split(":")[0])
        song_number = int(current_play.split(":")[1])
    except ValueError:
        print("The format is not correct. It should be like 1:1")
    else:
        print_song(band_number, song_number)
    change = input("\nPress C to change the song or any key to quit the app: ")
    if change.lower() == "c":
        continue
    else:
        break

print("Goodbye")
