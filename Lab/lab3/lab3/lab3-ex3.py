# lab 3 - exercise 3
##Write a Python program to compute the factorial of a positive integer provided by the user. Like in the previous exercises, the script must keep asking while the value provided by the user is not positive. This is a sample log of the execution of the program  (user input is in bold and underlined):
##
##
##enter a positive integer: -3
##enter a positive integer: -2
##enter a positive integer: 0
##enter a positive integer: -1
##enter a positive integer: 10
##10! is 3628800
##Useful functions: int, input,  print, range and the forms while, break and for
##############################
while True:
    n = int(input("enter a positive integer: "))
    if n > 0:
        break

fact = 1
for i in range(2,n+1):
    fact *= i # fact = fact * i

print(str(n) + "! is",fact)
