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
movies = ("Inception", "Interstellar", "The Dark Knight")
movies[1] = "Tenet"  # This will raise an error because tuples are immutable
print(movies)