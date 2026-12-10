# lab 5, exercise 2

infilepath  = input("input filepath: ")
outfilepath = input("output filepath: ")

outfile = open(outfilepath,"w")

with open(infilepath,"r") as f:
    while True:
        name = f.readline()
        if not name:
            break
        outfile.write("Name: " + name)
        outfile.write("Nickname: " + f.readline())
        outfile.write("Actor: " + f.readline() + "\n")

outfile.close()
print("Done.")

