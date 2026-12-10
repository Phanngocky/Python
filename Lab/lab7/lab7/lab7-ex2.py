# lab 7 - exercise 2

def celsius_to_fahrenheit(t):
    return 9*t/5+32

x = int(input("enter the start value: "))
y = int(input("enter the end value: "))

if x <= y:
    step = 1
else:
    step = -1

print("\n{0:<5s} {1:<5s}\n".format("Celsius","Fahrenheit"))

for t in range(x,y+step,step):
    print("{0:>5d}     {1:<5.2f}".format(t,celsius_to_fahrenheit(t)))
