# lab 6 - exercise 3

def search_pair(temperature,pairlist):
    for pair in pairlist:
        if pair[0] == temperature:
            return pair
    return None

def add_temperature(temperature,pairlist):
    p = search_pair(temperature,pairlist)
    if p == None:
        pairlist.append([ temperature, 1 ])
    else:
        p[1] += 1

# main script starts here

print("Welcome to the Temperature Counter\n")

filepath = input("Enter the path of the temperature file: ").strip()
infile = open(filepath,'r')
pairlist = []

for temp in infile:
    add_temperature(float(temp.strip()),pairlist)

pairlist.sort()

for pair in pairlist:
    print(pair[0],":",pair[1])

print("\nThank you for using the Temperature Counter")
