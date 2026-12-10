# lab 1 - exercise 3

subtotal = float(input("subtotal: "))
tax = float(input("tax (like 10 for 10%): "))
tip = float(input("tip (like 10 for 10%): "))

print("subtotal:", subtotal)
print("tax (" + str(tax) + "%): ",end="")
tax = round(subtotal * tax / 100,2)
print(tax);
print("tip (" + str(tip) + "%): ",end="")
tip = round(subtotal * tip / 100,2)
print(tip);
print("total:", round(subtotal + tax + tip,2))
