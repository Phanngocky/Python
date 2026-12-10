# lab 3 - exercise 1
#Write a Python script to secure the input from the user. The script asks the user to input a positive integer and keep asking for a #positive value if the user inputs a value less than or equel to 0. This is a sample log of the execution of the program  (user input is in #bold and underlined):


#enter a positive integer: -2
#enter a positive integer: -1
#enter a positive integer: 0
#enter a positive integer: 5
#your number is: 5
#Useful functions: int, input and the forms while and break
###################################################################
while True:
    n = int(input("enter a positive integer: "))
    if n > 0:
        break

#n = int(input("enter a positive integer: "))
#while n <= 0:
    #n = int(input("enter a positive integer: "))

print("your number is:",n)
