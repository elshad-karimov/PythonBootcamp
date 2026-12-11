# List Methods Practice
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

animals = ["dog", "cat", "mouse", "horse", "bear", "horse"]

# dir() lists every method of an object (we look at the ones without underscores)
print(dir(animals))

# index(element, start, stop) - index of the first match
index = animals.index("horse")
print(index)                        # 3
print(animals.index("horse", 4))    # 5 -> second horse
print(animals.index("horse", 4, 6)) # 5 (stop index is not included)
# animals.index("horse", 4, 5)      # ValueError: 'horse' is not in list

# append(element) - adds one element at the end, returns None
animals = ["dog", "cat", "mouse", "horse", "bear"]
print(animals.append("fox"))        # None
print(animals)

# extend(iterable) - adds all elements of another iterable at the end
animals = ["dog", "cat", "mouse", "horse", "bear"]
animals2 = ["fox", "rabbit"]
animals.extend(animals2)
print(animals)

# insert(index, element) - adds an element at a given index
animals = ["dog", "cat", "mouse", "horse", "bear"]
animals.insert(3, "rabbit")         # after "mouse"
print(animals)

# remove(element) - removes the first matching element, returns None
animals = ["dog", "cat", "mouse", "horse", "bear", "horse"]
print(animals.remove("horse"))      # None
print(animals)
# animals.remove("rabbit")          # ValueError: list.remove(x): x not in list

# count(element) - how many times the element appears
animals = ["dog", "cat", "mouse", "horse", "bear", "horse"]
count = animals.count("horse")
print(count)                        # 2
print(animals.count("cat"))         # 1

# pop(index) - removes the item at the index and RETURNS it
item = animals.pop(1)
print(item)                         # cat
print(animals)

# reverse() - reverses the original list, returns None
animals = ["dog", "cat", "mouse", "horse", "bear", "horse"]
reversed_list = animals.reverse()
print(reversed_list)                # None
print(animals)

# sort() - ascending by default, reverse=True for descending
animals.sort()
print(animals)
animals.sort(reverse=True)
print(animals)

numbers = [5, 2, 9, 1, 7, 3, 10, 4, 8, 6]
numbers.sort(reverse=True)
print(numbers)
numbers.sort()
print(numbers)

# copy() - returns a shallow copy
animals = ["dog", "cat", "mouse", "horse", "bear"]
new_animals = animals               # assignment: both names point to the same list
new_animals.append("fox")
print(animals)
print(new_animals)

animals = ["dog", "cat", "mouse", "horse", "bear"]
new_animals = animals.copy()        # a real copy: the old list is not affected
new_animals.append("fox")
print(animals)
print(new_animals)

# clear() - removes all elements, returns None
print(animals.clear())              # None
print(animals)                      # []
