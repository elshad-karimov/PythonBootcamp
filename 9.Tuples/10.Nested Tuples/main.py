# Nested Tuples

# Without parentheses around each club, the list gets 12 separate items
clubs = ["FC Barcelona", "Spain", 1899,
         "Real Madrid CF", "Spain", 1902,
         "Manchester United FC", "England", 1878,
         "Arsenal FC", "England", 1886]
print(len(clubs))

# With parentheses: a list of 4 tuples
clubs = [("FC Barcelona", "Spain", 1899),
         ("Real Madrid CF", "Spain", 1902),
         ("Manchester United FC", "England", 1878),
         ("Arsenal FC", "England", 1886),
         ]
print(len(clubs))

# f-string with indexing
for club in clubs:
    print(f"Club: {club[0]}, Country: {club[1]}, Year: {club[2]}")

# format() method
for club in clubs:
    print("Club: {}, Country: {}, Year: {}".format(club[0], club[1], club[2]))

# Unpack the tuple inside the loop body
for club in clubs:
    name, country, year = club
    print(f"Club: {name}, Country: {country}, Year: {year}")

# Unpack straight in the for statement
for name, country, year in clubs:
    print(f"Club: {name}, Country: {country}, Year: {year}")

# A tuple inside another tuple
clubs = (("FC Barcelona", "Spain", 1899),
         ("Real Madrid CF", "Spain", 1902),
         ("Manchester United FC", "England", 1878),
         ("Arsenal FC", "England", 1886),
         )
for name, country, year in clubs:
    print(f"Club: {name}, Country: {country}, Year: {year}")
