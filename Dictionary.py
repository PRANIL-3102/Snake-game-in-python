# A Dictionary is a collection which is unordered, changeable and indexed. In Python dictionaries are written with curly brackets, and they have keys and values.
student = {
    "name": "Pranil",
    "age": 21,
    "course": "B.Tech Computer Science",
    "university": "Brainware University"
}
print(student)
# We use curly brackets {} to create dictionaries.
#We can access the items of a dictionary by referring to its key name, inside square brackets [].
print(student["name"])
print(student["age"])
print(student["university"])
#We can also use the get() method to access the items.
print(student.get("course"))
#Let's add a new item to the dictionary by using a new index key and assigning a value to it.
student["email"] = "pranil@example.com"
#Let's update an existing key
student["age"] = 22
#Python automatically overwrites the existing value with the new value when we update an existing key.

#Removing items from a dictionary can be done using the pop() method, which removes the item with the specified key name.
#Three methods to remove items from a dictionary are pop(), popitem(), and del keyword.
#pop() method removes the item with the specified key name.
student.pop("course")
#popitem() method removes the last inserted item (in versions before Python 3.7, it removes an arbitrary item).
student.popitem()
#clear() method empties the dictionary.
student.clear()

#Q1. Predict the output of the following code snippet:
student = {
    "name": "Pranil",
    "age": 21,
    "age": 22
}
print(student["age"])

#Q2. Predict the output of the following code snippet:
games = {
    "game1": "GTA V",
    "game2": "Minecraft"
}
games["game3"] = "Valorant"
games["game1"] = "PUBG"
print(len(games))

#Create a Dictionary named laptop containing:brand, model, ram, storage, processor.
laptop = {
    "brand": "HP",
    "model": "Victus",
    "ram": "16GB",
    "storage": "512GB SSD",
    "processor": "Intel Core i5"
}
print(laptop["brand"])
laptop["ram"] = "32GB"
laptop["GPU"] = "RTX 2050"
laptop.pop("storage")
for key, value in laptop.items():
    print(key,":" , value)