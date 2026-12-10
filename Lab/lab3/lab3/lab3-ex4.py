# lab 3 - exercise 4
##
##fN_1 = 1
##fN = 1
##
##while True:
##    n = int(input("enter a positive integer: "))
##    if n > 0:
##        breakWrite a Python program to compute the Nth Fibonacci number, N a positive integer provided by the user. The Fibonacci sequence is defined by:
##
##Fn = Fn-1 + Fn-2  and  F1 = 1, F2 = 1
##
##Like in the previous exercises, the script must keep asking while the value provided by the user is not positive. This is a sample log of the execution of the program  (user input is in bold and underlined):
##
##
##enter a positive integer: -2
##enter a positive integer: -3
##enter a positive integer: 0
##enter a positive integer: -1
##enter a positive integer: 10
##the 10th Fibonacci number is 55
##The script should print the correct suffix among "st", "nd", "rd" or "th" depending of the value of N. These are sample logs of the execution of the program  (user input is in bold and underlined):
##
##
##enter a positive integer: 1
##the 1st Fibonacci number is 1
##
##enter a positive integer: 2
##the 2nd Fibonacci number is 1
##
##enter a positive integer: 3
##the 3rd Fibonacci number is 2
##
##enter a positive integer: 4
##the 4th Fibonacci number is 3
##Useful functions: int, input,  print, range and the forms while, break, for and if

#####################################    
for i in range(3,n+1):
    tmp = fN_1 + fN
    fN_1 = fN
    fN = tmp

ending = ["th", "st", "nd", "rd", "th", "th", "th", "th", "th", "th", "th"]
end = "th"
if n < 4 or n > 13:
    end = ending[ n % 10 ]
    
    
print("the", str(n) + end, "fibonacci number is", fN)
