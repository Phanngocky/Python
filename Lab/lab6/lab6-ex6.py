# lab 6 - exercise 6

def fill_dict(infile,dict):
    for line in infile:
        line = line.strip().split(",")
        rain = float(line[1])
        add_rainfall(float(rain),(line[0],rain),dict)

def add_rainfall(rain,city,dict):
    if rain not in dict:
        dict[rain] = set()
    dict[rain].add(city)
        
def select(dict,minimum,maximum):
    result = []
    for rain in dict:
        if minimum <= rain < maximum:
            result.extend(dict[rain])
    result.sort()
    return result
    
# main script starts here

dict = {}
filepath = input("Enter the path of the data file: ").strip()
infile = open(filepath,'r')

fill_dict(infile,dict)
infile.close()

while True:
    mini = input("Enter the minimum value for the range (nothing to exit): ")
    if mini == "":
        break
    mini = float(mini)
    maxi = float(input("Enter the maximum value for the range: "))
    print("Cities with rainfall in the range [",mini,",",maxi,"[:")
    print(select(dict,mini,maxi))

