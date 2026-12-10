# lab 2 - exercise 4

# equation solver

import math

print("This program is solving quadratic equation of the form:\n")
print("   2")
print("a x  + b x + c = 0\n")

a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))

delta = b**2 - 4*a*c

if delta < 0:
    print("no real solution")
elif delta > 0:
    rdelta = math.sqrt(delta)
    print("two solutions:",end=" ")
    print((- b - rdelta)/(2 * a),end=", ")
    print((- b + rdelta)/(2 * a))
else:
    print("one solution:",end=" ")
    print(- b / (2 *a))
