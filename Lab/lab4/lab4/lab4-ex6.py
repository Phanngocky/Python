# lab 4, exercise 6

user = input("Enter strings separated by exactly one space: ").strip().split()
bag = []

for s in user:
    if s not in bag:
        bag.append(s)
        
print("Your bag:",bag)
