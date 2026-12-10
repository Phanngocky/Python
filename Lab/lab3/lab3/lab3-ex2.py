# lab 3 - exercise 2
##Write a Python program to read N a positive integer from the user and to print the value of the sum 1 + 2 + ... + N. The script must keep asking while the value provided by the user is not positive, just like in exercise 1. This is a sample log of the execution of the program  (user input is in bold and underlined):
##
##
##enter a positive integer: -2
##enter a positive integer: -5
##enter a positive integer: 0
##enter a positive integer: -1
##enter a positive integer: 10
##the sum 1 + ... + 10 is 55
##Useful functions: int, input,  print, range and the forms while, break, for and if
###############################
while True:
    n = int(input("enter a positive integer: "))
    if n > 0:
        break

sum = 0
for i in range(1,n+1):
    sum += i

print("the sum 1 + ... +",n,"is",sum)
