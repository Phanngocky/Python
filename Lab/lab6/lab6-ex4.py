# lab 6 - exercise 4

def get_matrix():
    matrix = []
    for i in range(0,12):
        matrix.append([])
    return matrix

def get_content(filepath):
    infile = open(filepath,'r')
    years = ["Month/Year"]
    cols = []
    for line in infile:
        items = line.strip().split(",")
        years.append(items[0])
        cols.append( items[1:] )
    return ( years, cols)

def fill_matrix(matrix,cols):
    for col in cols:
        add_col(matrix,col)

def add_col(matrix,col):
    for line, value in zip(matrix,col):
        line.append(value)
    
def write_matrix(filepath,matrix,years):
    months = [ "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec" ]
    outfile = open(filepath,"w")
    outfile.write(",".join(years) + "\n")
    for row, month in zip(matrix,months):
        outfile.write(month + "," + ",".join(row) + "\n")
    outfile.close()
    
# main script starts here

print("Welcome to the File Converter\n")

inputfile = input("Enter the path of the file to convert: ").strip()
outputfile = input("Enter the path of the output file: ").strip()

print("Converting " + inputfile + " into " + outputfile + "... ",end="")

years, cols = get_content(inputfile)
matrix = get_matrix()
fill_matrix(matrix,cols)
write_matrix(outputfile,matrix,years)

print("Done!\n")

print("Thank you for using the File Converter")
