def add_temperature(temp,dict):
    if temp in dict:
        dict[temp] += 1
    else:
        dict[temp] = 1
        
# main script starts here

print("Lab 7 - Exercise 1\n")

filepath = input("Enter the path of the temperature file: ").strip()
infile = open(filepath,'r')
dict = {}

for temp in infile:
    add_temperature(float(temp.strip()),dict)

for temp in sorted(dict.keys()):
    print(temp,":",dict[temp])
