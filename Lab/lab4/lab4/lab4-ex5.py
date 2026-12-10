# lab 4, exercise 5

maxi = 5
bag = []

while len(bag) < maxi:
    new = int(input("Enter a number: "))
    if new in bag:
        print(new,"is already in the bag")
    else:
        bag.append(new)

print("Your bag:",bag)
