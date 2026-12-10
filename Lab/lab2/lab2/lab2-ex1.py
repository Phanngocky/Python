# lab 2 - exercise 1

# addition trainer

from random import randint

x = randint(100, 999)
y = randint(100, 999)

print("{0:>5n}\n+{1:>4n}\n----- (enter the result)".format(x,y))
z = int(input())

if z == x + y:
    print("Good answer!")
else:
    print("Wrong answer, correct answer is {0:<0n}".format(x + y))
