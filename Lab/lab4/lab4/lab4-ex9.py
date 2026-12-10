# lab 4, exercise 9
import random

loto = []

while len(loto) < 5:
    new = random.randint(1,49)
    if new not in loto:
        loto.append(new)

loto.sort()
loto = [ str(n) for n in loto ]
 
print("Your loto:", ", ".join(loto),'-',random.randint(1,10))

