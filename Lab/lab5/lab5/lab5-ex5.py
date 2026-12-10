# lab 5, exercise 5

cityFilepath = input("enter the city file path: ")

tempFilepath = input("enter the temperature file path: ")

outFilepath = input("enter the output file path: ")

outfile = open(outFilepath,"w")

with open(cityFilepath,'r') as c:
    with open(tempFilepath,'r') as t:
        while True:
            city = c.readline().strip()
            if not city:
                break
            temp = t.readline()
            outfile.write(city + ": " + temp)

outfile.close()