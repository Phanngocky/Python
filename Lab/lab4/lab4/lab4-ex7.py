# lab 4, exercise 7

even = []
odd  = []

while True:
    n = int(input("Enter a number: "))
    if n == 0:
        break
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)

print("The even numbers you entered:",even)
print("The odd numbers you entered:",odd)
