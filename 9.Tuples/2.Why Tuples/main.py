# Why Tuples?

club = ("FC Barcelona", "Spain", 1899)
print(club)

# Tuples are a sequence type, so we can use indexing (always square brackets)
print(club[0])
print(club[1])
print(club[2])

country_name = "Spain"
print(country_name[0])

# Tuples are immutable: this line raises
# TypeError: 'tuple' object does not support item assignment
# club[0] = "Real Madrid CF"

# To change the data, convert the tuple to a list first
club2 = list(club)
print(club)
print(club2)

club2[0] = "Real Madrid CF"
club2[2] = 1902  # keep the data correct: Real Madrid was founded in 1902
print(club2)
