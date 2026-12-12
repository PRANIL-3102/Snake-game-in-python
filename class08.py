#Lists in Python.

students = ["John", "Jane", "Jim", "Jill"]
print(students)

#Accessing elements in a list
classroom = ["Math", "Science", "History", "English"]
print(classroom[0])  # Output: Math
print(classroom[1])  # Output: Science
print(classroom[2])  # Output: History
print(classroom[3])  # Output: English

#Create a list of containing five of your favorite games and print the entire list.
favorite_games = ["Call Of Duty", "GTA V", "Cities Skyline II", "Free Fire", "Counter Strike"]
print(favorite_games)

#Create a list.
numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[4])
print(numbers[2])


#PART 2 ---- List Methods
#1. Append Method
#The append() method adds an element to the end of a list.
games = ["GTA V", "Minecraft", "COD"]
games.append("Counter Strike")
print(games)

#2. Insert Method
#The insert() method adds an element at a specified position in a list.
games.insert(1, "Free Fire")
print(games)

#3. Remove Method
#The remove() method removes the first occurrence of a specified element from a list.
games.remove("Minecraft")
print(games)

#4. Pop Method
#The pop() method removes and returns the last element from a list.
last_game = games.pop()
print(last_game)

#5. Sort Method
#The sort() method sorts the elements of a list in ascending order.
numbers = [40, 10, 30, 20, 50]
numbers.sort()
print(numbers)

#6. Reverse Method
#The reverse() method reverses the order of elements in a list.
numbers.reverse()
print(numbers)

#Practice Exercise
games = ["GTA V", "Minecraft", "COD", "Free Fire", "Counter Strike"]
games.append("Valorant")
games.insert(2, "Apex Legends")
games.remove("COD")
print(games)
length_of_games = len(games)
print("The length of the games list is:", length_of_games)


#PART 3 ---- Modifying Elements in a List
#You can modify elements in a list by accessing them using their index and assigning a new value
games[0] = "FIFA 21"
print(games)

#Practice Exercise
games = ["GTA V", "Minecraft", "COD", "Free Fire"]
games[2] = "Call of Duty"
games[3] = "PUBG"
games.remove("GTA V")
print(games)
length_of_games = len(games)
print("The length of the games list is:", length_of_games)


#PART 4 ---- List Slicing
#List slicing allows you to extract a portion of a list by specifying a range of indices.
games = ["GTA V", "Minecraft", "COD", "PUBG", "Valorant", "Apex"]
print(games[1:4])
print(games[:3])
print(games[2:])

#Practice Exercise
#Create a list containing 8 games and print only the middle four games using slicing.
games = ["GTA V", "Minecraft", "COD", "PUBG", "Valorant", "Apex", "FIFA 21", "Fortnite"]
middle_games = games[2:6]
print(middle_games)