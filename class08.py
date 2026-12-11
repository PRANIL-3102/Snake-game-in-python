#Lists in Python.

students = ["John", "Jane", "Jim", "Jill"]
print(students)

#Accessing elements in a list
classroom = ["Math", "Science", "History", "English"]
print(classroom[0])  # Output: Math
print(classroom[1])  # Output: Science
print(classroom[2])  # Output: History
print(classroom[3])  # Output: English

#Create a list of containing five of your favourite games and print the entire list.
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