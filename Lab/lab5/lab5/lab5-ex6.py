# lab 5, exercise 6

inFilepath  = input("input filepath: ")
outFilepath = input("output filepath: ")

outfile = open(outFilepath,"w")

with open(inFilepath,"r") as f:
    name = f.readline().strip()
    hours = []
    total = 0
    while True:
        x = f.readline().strip()
        if not x:
            break
        if not x.isnumeric():
            outfile.write(name + ": " + ", ".join(hours) + " (total: " + str(total) + ")\n")
            name = x
            hours = []
            total = 0
        else:
            hours.append(x)
            total += int(x)

outfile.close()
print("Done.")