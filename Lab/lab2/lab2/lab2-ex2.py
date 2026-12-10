# lab2 - exercise 2

# Comparing the area of two rectangles

lenght = float(input("length of rectangle 1: "))
width  = float(input("witdh of rectangle 1: "))
area1 = lenght * width

lenght = float(input("length of rectangle 2: "))
width  = float(input("witdh of rectangle 2: "))
area2 = lenght * width

if area1 < area2:
    print("rectangle 2 is bigger")
elif area1 > area2: # area1 >= area2
    print("rectangle 1 is bigger")
else: # area1 >= area2 AND area1 <= area2
    print("rectangle 1 and 2 have the same area")
