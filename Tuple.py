#We use parentheses to create a tuple. Tuples are similar to lists, but they are immutable, meaning their elements cannot be changed after creation.
#Tuples are defined using parentheses () instead of square brackets [].
#Example of a tuple
games = ("GTA V", "Minecraft", "COD", "PUBG", "Valorant")
#Accessing elements in a tuple
numbers = (10, 20, 30, 40, 50)
print(numbers[0])
print(numbers[4])
print(numbers[2])

#Tuples are immuutable.
#Look at this.
movies = ("Inception", "Interstellar", "The Dark Knight") # This will raise an error because tuples are immutable
print(movies)

#Tuple Methods
#Tuples have only two built-in methods: count() and index().
#1. Count Method
#The count() method returns the number of occurrences of a specified element in a tuple.
numbers = (10, 20, 30, 20, 40, 50)
count_of_20 = numbers.count(20)
print("The count of 20 in the tuple is:", count_of_20)

#2. Index Method
#The index() method returns the index of the first occurrence of a specified element in a tuple.
index_of_30 = numbers.index(30)
print("The index of 30 in the tuple is:", index_of_30)

#Practice Exercise
#Create a tuple containing five of you favorite games and print the first and last game in the tuple. Print the total number of games using len(). Find the index of "Minecraft" using index().
games = ("GTA V", "Minecraft", "COD", "PUBG", "Valorant")
print("The first game in the tuple is:", games[0])
print("The last game in the tuple is:", games[-1])
total_games = len(games)
print("The total number of games in the tuple is:", total_games)
index_of_minecraft = games.index("Minecraft")
print("The index of 'Minecraft' in the tuple is:", index_of_minecraft)