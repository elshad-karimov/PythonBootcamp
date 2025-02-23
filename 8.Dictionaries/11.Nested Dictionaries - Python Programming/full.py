# Nesting list inside dictionary
programming_language = {
    "Elshad" : ["Python", "Java", "C#"],
    "Renad" : "Scratch",
    "Edy" : "Java",
}

# Nesting dictionary inside dictionary
programming_language = {
    "Elshad" : { "favorite_languages" : ["Python", "Java", "C#"],
                 "experience": 10 
              },
    "Renad" : { "favorite_languages" : ["Scratch","Python"],
                "experience" : 2
              },
}

# Nesting dictionary inside list
programming_language = [
    {"user_name" : "Elshad",
     "favorite_languages" : ["Python", "Java", "C#"],
     "experience": 10 
    },
    {"user_name":"Renad",
     "favorite_languages" : ["Scratch","Python"],
     "experience" : 2
    },
]