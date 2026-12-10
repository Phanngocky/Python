# lab 5, exercise 4

filepath = input("enter your file path: ")

with open(filepath,"r") as f:
    themin = int(f.readline())
    count = 1
    themax = themin
    total = themin
    for x in f:
        x = int(x)
        count += 1
        total += x
        if x < themin:
            themin = x
        if x > themax:
            themax = x
    print("the min is",themin)
    print("the max is",themax)
    print("the average is",round(total/count,2))
