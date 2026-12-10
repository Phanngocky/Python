# lab 1 - exercise 5

string = input("your string: ")
length = len(string)

topbot = "+" * (length + 4)
wspace = "+" + (" " * (length + 2)) + "+"

print()
print(topbot)
print(wspace)
print("+ " + string + " +")
print(wspace)
print(topbot)
