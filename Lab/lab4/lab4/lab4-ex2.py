# lab 4 - exercise 2
"""Write a Python program to compute the minimum and the maximum values from a sequence of integers. The user should enter a string made of integer values separated by exactly one space. This is a sample log of the execution of the program  (user input is in bold and underlined):

your numbers: 23 12 56 10 43 67 32
min = 10, max = 67
your numbers: 25
min = 25, max = 25

Useful functions: input, print, split, str"""


string = input("your numbers: ")
ll = string.strip(" ").split(" ")
l = [ int(s) for s in ll ]
print("min = " + str(min(l)) + ", max = " + str(max(l)))
