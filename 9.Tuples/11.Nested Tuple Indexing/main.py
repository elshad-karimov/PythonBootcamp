# Nested Tuple Indexing

clubs = (("FC Barcelona", "Spain", 1899,
            [
                (3, "Pique"),
                (5, "Busquets"),
                (7, "Dembele"),
            ]
         ),
         ("Real Madrid CF", "Spain", 1902,
            [
                (7, "Hazard"),
                (9, "Benzema"),
                (10, "Modric"),
            ]
         ),
         ("Manchester United FC", "England", 1878,
            [
                (6, "Pogba"),
                (7, "Ronaldo"),
                (14, "Lingard"),
            ]
         ),
         ("Arsenal FC", "England", 1886,
            [
                (7, "Lacazette"),
                (14, "Aubameyang"),
                (16, "Holding"),
            ]
         ),
         )

print(clubs)

# Step by step
team = clubs[1]
print(team)

country = team[1]
print(country)

players = team[3]
print(players)

player_details = players[2]
print(player_details)

player_name = player_details[1]
print(player_name)

# The same in one line
print(clubs[1][3])
print(clubs[1][3][2])
print(clubs[1][3][2][1])

# The player list is a list, so it can change even inside a tuple
print(clubs[0][3])
player = clubs[0][3].pop(0)  # Pique leaves Barcelona
print(player)
clubs[2][3].append(player)   # ...and joins Manchester United
print(clubs[0])
print(clubs[2])
