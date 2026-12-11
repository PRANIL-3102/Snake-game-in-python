#Conditional Statements

##If statement
x = 10
if x > 5:
    print("x is greater than 5")

##If-Else statement
y = 3
if y > 5:
    print("y is greater than 5")
else:
    print("y is not greater than 5")

##If-Elif-Else statement
z = 7
if z > 10:
    print("z is greater than 10")
elif z > 5:
    print("z is greater than 5 but less than or equal to 10")
else:
    print("z is less than or equal to 5")

#Building Grading System.
Name = input("Enter your name: ")
marks = int(input("Enter your marks: "))
if marks < 0 or marks > 100:
    print("Invalid marks entered. Please enter marks between 0 and 100.")
if marks >= 90:
    print(Name + ", Excellent!")
elif marks >= 80:
    print(Name + ", Very Good!")
elif marks >= 70:
    print(Name + ", Good!")
elif marks >= 60:
    print(Name + ", Average!")
else:
    print(Name + ", Poor!")

#Logical Operators
#And Operator
age = 20
print(age >= 18 and age <= 30)
#Or Operator
marks = 105
print(marks < 0 or marks > 100)
#Not Operator
is_raining = False
print(not is_raining)

#Write a program for a simple  login system.
username = "admin"
password = "password123"
input_username = input("Enter your username: ")
input_password = input("Enter your password: ")
if input_username == username and input_password == password:
    print("Login successful!")
else:
    print("Invalid username or password.")