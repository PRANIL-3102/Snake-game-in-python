#Loop control Statements

#Write a program that prints number from 1 to 10, but skips number 5.
for i in range(1, 11):
    if i == 5:
        continue
    print(i)

#Break Statement
for i in range(1, 11):
    if i == 6:
        break
    print(i)

#Write a program that prints number from 1 to 20 , skips all even numbers using continue, stops completely when it reaches 15 using break.
for i in range(1, 21):
    if i % 2 == 0:
        continue
    if i == 15:
        break
    print(i)