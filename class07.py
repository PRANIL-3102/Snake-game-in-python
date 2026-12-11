#Loop control Statements

#Write a program that prints number from 1 to 10, but skips number 5.
for i in range(1, 11):
    if i == 5:
        continue
    print(i)