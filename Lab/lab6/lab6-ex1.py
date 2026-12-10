# lab 6 - exercise 1

filepath = input("enter the filepath: ")
infile = open(filepath,'r')
    
l = [ line.strip().split(' ') for line in infile ]

bycity = [ ( pair[0], float(pair[1]) ) for pair in l ]
bydata = [ ( float(pair[1]), pair[0] ) for pair in l ]

bycity.sort()
bydata.sort()

print()
print("{0:^12}       {1:^12}".format("By City","By Data"))
for p1, p2 in zip(bycity,bydata):
    print("{0:<8}{1:<2.1f}       {2:<2.1f} {3:<}".format(p1[0],p1[1],p2[0],p2[1]))
