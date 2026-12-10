# lab 5, exercise 1

filepath = input("enter your file path: ")

total = 0
count = 0
with open(filepath,"r") as f:
    for n in f:
        count += 1
        total += int(n)
    print("count:",count,", average:",round(total/count,2))
