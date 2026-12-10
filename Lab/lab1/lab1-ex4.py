# lab 1 - exercise 4

pay = float(input("amount to pay: "))
paid = float(input("amount paid: "))

print("your change:", paid - pay)

pay = int(pay*100)
paid = int(paid*100)
change = paid - pay

print("dollars:", change//100)
change %= 100 # change = change % 100
# change = change - change*(change//100)

print("quarters:", change//25)
change %= 25

print("dimes:", change//10)
change %= 10

print("nickels:", change//5)
change %= 5

print("cents:", change)
