#Loops in Python.

#For loop
for i in range(5):
    print("Hello, World!")

#While loop
count = 1
while count <= 5:
    print(count)
    count = count + 1

#examples
for i in range(3):
    print(i)

for i in range(1, 6):
    print(i)

count = 5
while count > 0:
    print(count)
    count = count - 2

#Write the multiplication table of 5 using a for loop.
number = 5
for i in range(1, 21):
    result = number * i
    print(f"{number} x {i} = {result}")