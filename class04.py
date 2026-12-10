#Operators in Python.

#Addition Operator
a = 10
b = 5
sum = a + b
print("The sum of", a, "and", b, "is:", sum)

#Subtraction Operator
difference = a - b
print("The difference between", a, "and", b, "is:", difference)

#Multiplication Operator
product = a * b
print("The product of", a, "and", b, "is:", product)

#Division Operator
quotient = a / b
print("The quotient of", a, "divided by", b, "is:", quotient)

#Modulus Operator
print(17 % 5)

#Floor Division Operator
print(17 // 5)

#Exponentiation Operator
print(2 ** 4)

#tricky one!
x = 10
x = x + 5
x = x * 2
x = x - 10
print(x)

# Write a program that:
#1. Takes two numbers as input from the user.
#2. Adds them.
#3. Multiplies them.
#4. Divides the first number by the second number.
#5. Prints all three results.

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
print("The sum of", first_number, "and", second_number, "is:", first_number + second_number)
print("The product of", first_number, "and", second_number, "is:", first_number * second_number)
if second_number != 0:
    print("The quotient of", first_number, "divided by", second_number, "is:", first_number / second_number)
