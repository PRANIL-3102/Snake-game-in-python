#A set is a collection of unique elements.
#The most important feature of a set is that it does not allow duplicate values.
#Sets are defined using curly braces {} or the set() constructor.
numbers = {10, 20, 30, 40, 50}
print(numbers)
print(type(numbers))
#Create a set containing these numbers: 10, 20, 30, 40, 10, 20, 50. then
#print the set , add 60, remove 30, print the final set. Print the total number of elements.
numbers = {10, 20, 30, 40, 10, 20, 50}
print(numbers)
numbers.add(60)
numbers.remove(30)
print(numbers)
print(len(numbers))

#NEXT PART ---- SET OPERATIONS
#Set operations include union, intersection, difference, and symmetric difference.
#Union: The union of two sets is a set containing all unique elements from both sets.
football_players = {"Messi", "Ronaldo", "Neymar", "Mbappe"}
cricket_players = {"Virat Kohli", "Rohit Sharma", "MS Dhoni", "Neymar"}
print(football_players | cricket_players)

#Intersection: The intersection of two sets is a set containing only the elements that are common to both sets.
print(football_players & cricket_players)

#Difference: The difference of two sets is a set containing the elements that are in the first set but not in the second set.
print(football_players - cricket_players)

#Practice: Write a program using these given sets.
frontend = {"HTML", "CSS", "JavaScript", "React"}
backend = {"Python", "Java", "Node.js", "JavaScript"}

# Union of frontend and backend
print("Union:", frontend | backend)

# Intersection of frontend and backend
print("Intersection:", frontend & backend)

# Difference of frontend and backend
print("Difference:", frontend - backend)
print("Difference:", backend - frontend)
