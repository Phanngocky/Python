# lab 2 - exercise 6

# seconds converter

n = int(input("enter the total number of seconds: "))

q = n // 86400
if q > 0:
    print(q,"day(s)",end=" ")

n %= 86400 # n = n % 86400
q = n // 3600
if q > 0:
    print(q,"hour(s)",end=" ")

n %= 3600
q = n // 60
if q > 0:
    print(q,"minute(s)",end=" ")
    
n %= 60
if n > 0:
    print(n,"second(s)")
