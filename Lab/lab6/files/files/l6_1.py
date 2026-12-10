ct_tuple=()
ct_list=[]
with open("data.txt", "r") as f:
    for i in f:
        #l=f.readline()
        i=i.strip().split(' ')
        ct=[i[0],i[1]]
        ct_list.append(ct)
        print(i)
print(ct_list)   
ct_list.sort()
print(ct_list)
for i in ct_list:
    print("  ",i[0] ,i[1], "")
f.close()
