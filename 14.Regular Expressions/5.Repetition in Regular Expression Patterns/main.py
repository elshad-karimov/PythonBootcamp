# Repetition in Regular Expression Patterns ( ?, *, +, {} )
import re

# ? -> match zero or one repetition
regex = re.compile(r'a?')
mo = regex.search('apple')
print(mo)
mo = regex.search('pple')
print(mo)  # matches the empty string

regex = re.compile(r'bana?na')
print(regex.search('banana'))
print(regex.search('banna'))
print(regex.search('banaana'))

# ? with groups
iron_regex = re.compile(r'Iron(Wo)?man')
mo = iron_regex.search('The Adventures of Ironman')
print(mo)
print(iron_regex.search('The Adventures of IronWoman'))
print(iron_regex.search('The Adventures of IronWoWoman'))

# Optional area code
phone_regex = re.compile(r'(\d\d\d-)?\d\d\d-\d\d\d\d')
mo = phone_regex.search('This is my phone number 666-777-8888')
print(mo)
mo = phone_regex.search('This is my phone number 777-8888')
print(mo)

# Escaping ?
quest_regex = re.compile(r'drink\?')
mo = quest_regex.search('Do you want a drink?')
print(mo)
quest_regex = re.compile(r'drink?')
print(quest_regex.search('Do you want a drin'))  # k is optional

# * -> match zero or more repetitions
regex = re.compile(r'foo-*bar')
print(regex.search('foobar'))
print(regex.search('foo-bar'))
print(regex.search('foo--bar'))
print(regex.search('foo--------bar'))
regex = re.compile(r'foo-?bar')
print(regex.search('foo--------bar'))

iron_regex = re.compile(r'Iron(Wo)*man')
print(iron_regex.search('The Adventures of Ironman'))
print(iron_regex.search('The Adventures of IronWoman'))
print(iron_regex.search('The Adventures of IronWoWoWoWoman'))

star_regex = re.compile(r'drink\*')
print(star_regex.search('Do you want a drink*'))

# + -> match one or more repetitions
regex = re.compile(r'foo-+bar')
print(regex.search('foobar'))
print(regex.search('foo-bar'))
print(regex.search('foo-------bar'))

iron_regex = re.compile(r'Iron(Wo)+man')
print(iron_regex.search('The Adventures of Ironman'))
print(iron_regex.search('The Adventures of IronWoman'))
print(iron_regex.search('The Adventures of IronWoWoWoWoman'))

# Escaping +, ? and *
regex = re.compile(r'\+\?\*')
print(regex.search('I have learned about +?* regex syntax'))
regex = re.compile(r'(\+\?\*)+')
print(regex.search('I have learned about +?*+?*+?* regex syntax'))

# {} -> match an explicitly specified number of repetitions
regex = re.compile(r'foo-{1}bar')
print(regex.search('foobar'))
print(regex.search('foo-bar'))
regex = re.compile(r'foo-{2}bar')
print(regex.search('foo-bar'))
print(regex.search('foo--bar'))

regex = re.compile(r'foo-{2,5}bar')
print(regex.search('foo----bar'))
print(regex.search('foo------bar'))
regex = re.compile(r'foo-{,5}bar')
print(regex.search('foobar'))
regex = re.compile(r'foo-{1,}bar')
print(regex.search('foo-----------bar'))
print(regex.search('foobar'))
regex = re.compile(r'foo-{,}bar')
print(regex.search('foobar'))

# {} with groups
phone_regex = re.compile(r'((\d\d\d-)?\d\d\d-\d\d\d\d(,)?){3}')
mo = phone_regex.search('These are my numbers 666-444-3333,444-3333,111-222-3333')
print(mo)
# Same as writing the pattern three times
phone_regex = re.compile(r'((\d\d\d-)?\d\d\d-\d\d\d\d(,)?)((\d\d\d-)?\d\d\d-\d\d\d\d(,)?)((\d\d\d-)?\d\d\d-\d\d\d\d(,)?)')
print(phone_regex.search('These are my numbers 666-444-3333,444-3333,111-222-3333'))

phone_regex = re.compile(r'((\d\d\d-)?\d\d\d-\d\d\d\d(,)?){2,4}')
print(phone_regex.search('These are my numbers 666-444-3333,444-3333,111-222-3333'))
phone_regex = re.compile(r'((\d\d\d-)?\d\d\d-\d\d\d\d(,)?){4,5}')
print(phone_regex.search('These are my numbers 666-444-3333,444-3333,111-222-3333'))
