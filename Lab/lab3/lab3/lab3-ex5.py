# lab 3 - exercise 5
##Write a Python program to read a sequence of non-zero integer from the user and to print the maximum, minimum, count and average of those numbers. The user can enter an arbitrary number of values and must enter the value 0 to stop (0 is not considered as one the number in the sequence, it is only used to say "stop"). This is a sample log of the execution of the program  (user input is in bold and underlined):
##
##
##enter an integer or 0 to exit: 5
##enter an integer or 0 to exit: 10
##enter an integer or 0 to exit: 2
##enter an integer or 0 to exit: 8
##enter an integer or 0 to exit: 12
##enter an integer or 0 to exit: 7
##enter an integer or 0 to exit: 4
##enter an integer or 0 to exit: 0
##
##you entered 7 values
##the min and max you entered are 2 and 12
##the sum is 48
##the average is 6.86
##Useful functions: int, input,  print, count and the forms while and if
####################################
n = int(input("enter an integer: "))

min = max = n
sum = 0
count = 0

while n != 0:
    sum = sum + n
    count = count + 1
    if n < min:
        min = n
    elif n > max:
        max = n
    n = int(input("enter an integer or 0 to exit: "))

if count == 0:
    print("\nYou entered no value")
else:
    print("\nyou entered", count, "values")
    print("the min and max you entered are", min, "and", max)
    print("the sum is", sum)
    print("the average is",round(sum/count,2))

