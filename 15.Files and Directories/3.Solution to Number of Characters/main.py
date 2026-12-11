# Solution to Number of Characters
def number_of_characters(filepath):
    with open(filepath) as file:
        for index, row in enumerate(file):
            print(f"Line:{index+1} - {len(row)} characters")

number_of_characters("pythonwiki.txt")
