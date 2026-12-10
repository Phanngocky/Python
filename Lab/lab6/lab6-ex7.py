
def frequency(c,n):
    return 100 * c / n
    
def count(file,table):
    n = 0
    for line in file:
        for word in line.strip().split():
            n += 1
            if word in table:
                table[word] += 1
            else:
                table[word] = 1
    return n

def valid(f):
    return 0.01 <= f <= 0.1

def distance(table1,n1,table2,n2):
    metric = 0
    for word in table1:
        f1 = frequency(table1[word],n1)
        if word in table2:
            f2 = frequency(table2[word],n2)
            if valid(f1) and valid(f2):
                metric += (f1 - f2)**2
    return metric
    
# main script starts here

print("Lab 7 - Exercise 5\n")

filepath1 = input("Enter the path of file 1: ").strip()
file1 = open(filepath1,'r')
filepath2 = input("Enter the path of file 2: ").strip()
file2 = open(filepath2,'r')
filepath3 = input("Enter the path of file 3: ").strip()
file3 = open(filepath3,'r')

table1 = {}
table2 = {}
table3 = {}

n1 = count(file1,table1)
n2 = count(file2,table2)
n3 = count(file3,table3)

d12 = distance(table1,n1,table2,n2)
d13 = distance(table1,n1,table3,n3)
d23 = distance(table2,n2,table3,n3)

print("distance between text 1 and 2:",d12)
print("distance between text 1 and 3:",d13)
print("distance between text 2 and 3:",d23)
