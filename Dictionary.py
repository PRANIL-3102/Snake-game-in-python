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
