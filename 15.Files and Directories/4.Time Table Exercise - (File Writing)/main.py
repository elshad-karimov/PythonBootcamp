# Time Table Exercise - (File Writing)
# Creates timetable.txt in the current working directory with the times tables from 2 to 20.

with open("timetable.txt", "w") as timetable_file:
    for i in range(2, 21):
        for j in range(1, 21):
            print(f"{i} times {j} = {i * j}", file=timetable_file)
        print("-" * 18, file=timetable_file)

# Use "a" (append) instead of "w" to keep the old content and add to the end of the file.
